#!/usr/bin/env python3
"""Assemble development-only pre-release ZIP; never produce a final submission."""
import argparse
import ast
import csv
import hashlib
import json
from pathlib import Path, PurePosixPath
import shutil
import stat
import tempfile
import zipfile

NOTEBOOKS = (
    'Exercise_1_MLP_Submission.ipynb', 'Exercise_2_CNN_Portable.ipynb',
    'Exercise_3_Regularisation.ipynb', 'Exercise_4_Width_and_Depth.ipynb',
)
E2 = '20261203T192959262391Z'
E1 = '20261203T191855404613Z'
BUNDLES = {E1: ('3722dbb3e713a54571939ddc36b8e6900a59bb60b5f19fc92fbf66f0f1b9c4a8', 23),
           E2: ('d495c89af1c5387984abbed3820d2e37d2771aab272bdaefe1febbb7e5854ce5', 26)}
CAMPAIGN = Path('results/training/E3_REGULARISATION/formal_campaign')
AGGREGATED = CAMPAIGN.parent / 'aggregated_training'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def require(ok, message):
    if not ok:
        raise ValueError(message)


def safe_name(name):
    p = PurePosixPath(name)
    require(name and not p.is_absolute() and '..' not in p.parts and
            '\\' not in name and ':' not in name and p.as_posix() == name,
            f'Unsafe ZIP entry: {name}')
    return p


def add_bundle(path, run_id, stage):
    expected, count = BUNDLES[run_id]
    require(sha(path.read_bytes()) == expected, f'Wrong original bundle: {run_id}')
    with zipfile.ZipFile(path) as z:
        files = [i for i in z.infolist() if not i.is_dir()]
        require(len(files) == count and z.testzip() is None, 'Invalid original bundle inventory')
        require(len({i.filename.casefold() for i in files}) == count, 'Duplicate original bundle member')
        for i in files:
            rel = safe_name(i.filename)
            require(rel.parts[0] == run_id and len(rel.parts) >= 2 and
                    not stat.S_ISLNK(i.external_attr >> 16), 'Unsafe original bundle entry')
            dest = stage / 'checkpoints' / Path(*rel.parts)
            dest.parent.mkdir(parents=True, exist_ok=True)
            with dest.open('xb') as f:
                f.write(z.read(i))
    if run_id == E2:
        root = stage / 'checkpoints' / E2
        manifest = json.loads((root / 'artifact_manifest.json').read_text())
        require(len(manifest) == 25 and all(sha((root / n).read_bytes()) == h for n, h in manifest.items()), 'Original E2 artifact mismatch')


def frozen_hashes(repo):
    source = ast.parse((repo / 'src/e3_experiment.py').read_text(encoding='utf-8'))
    for node in source.body:
        if isinstance(node, ast.Assign) and any(isinstance(x, ast.Name) and x.id == 'FROZEN_SOURCE_HASHES' for x in node.targets):
            return ast.literal_eval(node.value)
    raise ValueError('Missing E3 frozen source hash inventory')


def build(repo, output, e2_bundle, e1_bundle=None, source_ref='unrecorded'):
    repo, output = repo.resolve(), output.resolve()
    require(output.name.endswith('_PreRelease_Submission_Candidate.zip'), 'Explicit pre-release filename required')
    require(not output.exists() and not output.is_relative_to(repo), 'Output must be new and outside source')
    paths = {Path('notebooks') / n for n in NOTEBOOKS}
    paths.update(p.relative_to(repo) for folder in ('src', 'tests') for p in (repo / folder).rglob('*.py') if '__pycache__' not in p.parts)
    paths.update(Path('configs') / n for n in ('baseline.yaml', 'exercise2.yaml', 'exercise3.yaml', 'exercise4_depth.yaml', 'exercise4_width.yaml', 'splits/cifar10_split.json'))
    paths.update(map(Path, ('EXPERIMENT_PROTOCOL.md', 'experiment_results.csv', 'scripts/compare_baselines.py', 'scripts/prepare_submission_candidate.py', 'requirements-portable-cpu.txt', 'requirements-colab-observed.txt', 'docs/SUBMISSION_README_TEMPLATE.md')))
    paths.update(Path('results/training/E2_CNN') / E2 / n for n in ('aggregate_metrics.csv', 'epoch_metrics.csv', 'selected_metrics.csv'))
    paths.add(CAMPAIGN / 'campaign.json')
    paths.update(CAMPAIGN / str(i) / n for i in range(6) for n in ('ack.json', 'receipt.json', 'permit.json', 'run.zip'))
    paths.update(AGGREGATED / n for n in ('aggregate_metrics.csv', 'selected_metrics.csv', 'epoch_metrics.csv', 'combined_selection_manifest.json', 'sha256_manifest.json'))
    for name, digest in frozen_hashes(repo).items():
        paths.add(Path(name))
        require(sha((repo / name).read_bytes()) == digest, 'Frozen file changed: ' + name)
    index = json.loads((repo / AGGREGATED / 'combined_selection_manifest.json').read_text())
    expected_keys = {(c, s) for c in ('E3-DROPOUT', 'E3-AUG') for s in (42, 123, 2026)}
    require(index['official_test_access'] is False and len(index['entries']) == 6 and {(x['condition'], x['seed']) for x in index['entries']} == expected_keys, 'Unexpected E3 selections')
    for i, entry in enumerate(index['entries']):
        require(entry['archive_path'] == (CAMPAIGN / str(i) / 'run.zip').as_posix(), 'Unexpected campaign archive path')
        require(sha((repo / entry['archive_path']).read_bytes()) == entry['archive_sha256'], 'E3 archive changed')
    with (repo / 'experiment_results.csv').open(newline='', encoding='utf-8') as f:
        require(all(not row.get('test_accuracy') and not row.get('generalisation_gap_pp') for row in csv.DictReader(f)), 'This builder only packages pre-release development records')
    with tempfile.TemporaryDirectory(prefix='pusl3123_candidate_') as temp:
        stage = Path(temp) / 'PUSL3123_PreRelease_Candidate'
        stage.mkdir()
        for rel in sorted(paths):
            safe_name(rel.as_posix())
            src = repo / rel
            require(src.is_file() and not src.is_symlink() and src.resolve().is_relative_to(repo), f'Missing or unsafe source: {rel}')
            dst = stage / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        for n in NOTEBOOKS:
            nb = json.loads((stage / 'notebooks' / n).read_text())
            code = [c for c in nb['cells'] if c['cell_type'] == 'code']
            require('MODE = "reproduce_results"' in ''.join(code[0]['source']), 'Unsafe default mode: ' + n)
        add_bundle(e2_bundle, E2, stage)
        if e1_bundle is not None:
            add_bundle(e1_bundle, E1, stage)
        shutil.copyfile(stage / 'docs/SUBMISSION_README_TEMPLATE.md', stage / 'README.md')
        state = dict(status='PRE_RELEASE_NOT_FOR_SUBMISSION', source_ref=source_ref,
                     e1_original_bundle_present=e1_bundle is not None, e2_original_bundle_present=True,
                     notebook_count=4, e3_original_training_archives=6,
                     official_test_results_included=False, group_release_verified=False,
                     final_submission_approved=False)
        (stage / 'candidate_status.json').write_text(json.dumps(state, indent=2)+'\n', encoding='utf-8')
        manifest = {p.relative_to(stage).as_posix(): sha(p.read_bytes()) for p in sorted(stage.rglob('*')) if p.is_file()}
        (stage / 'sha256_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n', encoding='utf-8')
        require(len(list(stage.rglob('*.ipynb'))) == 4, 'Unexpected notebook count')
        output.parent.mkdir(parents=True, exist_ok=True)
        with zipfile.ZipFile(output, 'x', compression=zipfile.ZIP_DEFLATED) as z:
            for p in sorted(stage.rglob('*')):
                if p.is_file():
                    z.write(p, p.relative_to(stage.parent).as_posix())
        with zipfile.ZipFile(output) as z:
            base = stage.name + '/'
            require(z.testzip() is None and set(z.namelist()) == {base+n for n in manifest} | {base+'sha256_manifest.json'}, 'ZIP inventory mismatch')
            require(all(sha(z.read(base+n)) == h for n, h in manifest.items()), 'ZIP manifest mismatch')
        print(json.dumps({**state, 'manifest_entries':len(manifest), 'archive_sha256':sha(output.read_bytes())}, indent=2))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--repo', required=True, type=Path)
    parser.add_argument('--output', required=True, type=Path)
    parser.add_argument('--e2-bundle', required=True, type=Path)
    parser.add_argument('--e1-bundle', type=Path)
    parser.add_argument('--source-ref', default='unrecorded')
    args = parser.parse_args()
    build(args.repo, args.output, args.e2_bundle, args.e1_bundle, args.source_ref)
