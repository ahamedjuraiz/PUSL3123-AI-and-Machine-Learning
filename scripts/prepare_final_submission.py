#!/usr/bin/env python3
"""Build a gated four-notebook audit candidate; never grant submission approval."""
import argparse
import ast
import csv
import hashlib
import json
import re
import shutil
import stat
import tempfile
import zipfile
from pathlib import Path
from prepare_submission_candidate import (
    NOTEBOOKS, E1, E2, CAMPAIGN, AGGREGATED, add_bundle,
    frozen_hashes, require, safe_name,
)

FROZEN_PROTOCOL = Path('provenance/e3_frozen/EXPERIMENT_PROTOCOL.md')
RELEASE = Path('configs/heldout_group_release_2026-12-06.json')
E3_TEST = Path('results/test/E3_REGULARISATION/E3_TEST_RESULTS_wv3tzaex.zip')
E3_F1 = Path('validation/evidence/E3_F1/E3_Independent_Metric_Verification.zip')
ACCEPTANCE = Path('configs/e3_existing_test_acceptance_2026-12-07.json')
SELECTION_SHA = 'c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0'
TEST_SHA = '34ab66ead82541b996ba6c04778feaf3c29b504a69d2efa8e3ed648ba4249683'
F1_SHA = 'ed02d9f403ca890c9709d8a2f5a3da32fa7841362c8db0d6046efab73a696121'
RELEASE_SHA = '4bf717d4e57638f4a1e17ecc27538aee0766e1fcd7028ba7d013a33b31054851'
E1_BUNDLE_SHAS = {
    '3722dbb3e713a54571939ddc36b8e6900a59bb60b5f19fc92fbf66f0f1b9c4a8',
    '68d0865a61c020e218b4465d9e69ca650ae23dabf467d6a985da8285ac47de9a',
}
MEMBERS = {'Juraiz', 'Shamha', 'Amandi'}
SEEDS = {42, 123, 2026}


def digest(p):
    with p.open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(p):
    return json.loads(p.read_text(encoding='utf-8'))


def safe_file(root, rel):
    p = root / safe_name(str(rel))
    require(p.is_file() and not p.is_symlink() and p.resolve().is_relative_to(root), f'Missing or unsafe file: {rel}')
    return p


def canonical_sha(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True, separators=(',', ':')).encode()).hexdigest()


def check_notebook(p):
    nb = read(p)
    cells = [c for c in nb['cells'] if c['cell_type'] == 'code']
    require(cells and re.search(r'^MODE\s*=\s*[\"\']reproduce_results[\"\']', ''.join(cells[0]['source']), re.M), f'Unsafe default: {p.name}')
    return nb


def normalise_ids(nb):
    seen = set()
    for i, cell in enumerate(nb['cells']):
        value = cell.get('id', '')
        if not re.fullmatch(r'[A-Za-z0-9_-]{1,64}', value) or value in seen:
            value = f'cell-{i:06d}'
            while value in seen:
                value += '-x'
            cell['id'] = value
        seen.add(value)
    if nb.get('nbformat') == 4:
        nb['nbformat_minor'] = max(5, nb.get('nbformat_minor', 0))
    return nb


def verify_manifest(root, manifest_path):
    entries = read(manifest_path)
    require(isinstance(entries, dict) and entries, f'Empty manifest: {manifest_path}')
    for name, expected in entries.items():
        require(digest(safe_file(root, name)) == expected, f'Hash mismatch: {name}')
    return len(entries)


def e1_member_inventory(notebook):
    nb = read(notebook)
    lines = [line.strip() for cell in nb['cells'] if cell['cell_type'] == 'code'
             for line in ''.join(cell['source']).splitlines()]
    matches = [line for line in lines if line.startswith('original_hashes = json.loads(')]
    require(len(matches) == 1, 'Pinned E1 member inventory missing or ambiguous')
    literal = matches[0].removeprefix('original_hashes = json.loads(').removesuffix(')')
    entries = json.loads(ast.literal_eval(literal))
    require(len(entries) == 23 and all(re.fullmatch(r'[0-9a-f]{64}', h) for h in entries.values()), 'Invalid E1 member inventory')
    for name in entries:
        safe_name(name)
    return entries


def add_verified_e1_bundle(bundle, stage, expected):
    require(digest(bundle) in E1_BUNDLE_SHAS, 'Unrecognised original E1 ZIP digest')
    with zipfile.ZipFile(bundle) as z:
        files = [i for i in z.infolist() if not i.is_dir()]
        names = {E1+'/'+name for name in expected}
        require(len(files) == len(expected) and {i.filename for i in files} == names and z.testzip() is None, 'E1 ZIP inventory/CRC mismatch')
        for i in files:
            safe_name(i.filename)
            require(not stat.S_ISLNK(i.external_attr >> 16), 'E1 ZIP symlink forbidden')
            payload = z.read(i)
            require(hashlib.sha256(payload).hexdigest() == expected[i.filename.removeprefix(E1+'/')], f'E1 original member mismatch: {i.filename}')
            dst = stage / 'checkpoints' / i.filename
            dst.parent.mkdir(parents=True, exist_ok=True)
            with dst.open('xb') as f:
                f.write(payload)


def check_acceptance(root, trusted):
    p = safe_file(root, ACCEPTANCE)
    require(re.fullmatch(r'[0-9a-f]{64}', trusted or '') and digest(p) == trusted, 'Independent acceptance hash required')
    a = read(p)
    require(digest(safe_file(root, RELEASE)) == RELEASE_SHA, 'Corrected release hash mismatch')
    require(a.get('status') == 'ACCEPTED_EXISTING_E3_TEST_RESULTS' and set(a.get('approved_by', [])) == MEMBERS, 'Explicit group acceptance missing')
    require(a.get('no_test_driven_changes_confirmed') is True and a.get('original_group_approval_verified') is False and a.get('repeat_evaluation_authorised') is False, 'Chronology/deviation confirmation missing')
    require(len(a.get('approved_by', [])) == 3, 'Duplicate approval names')
    require(a.get('release_sha256') == digest(safe_file(root, RELEASE)) and a.get('selection_sha256') == SELECTION_SHA and a.get('test_zip_sha256') == TEST_SHA and a.get('restoration_audit_sha256') == F1_SHA, 'Acceptance evidence binding mismatch')
    decision = Path(safe_file(root, a['decision_reference']).relative_to(root))
    require(decision.parts[0] == 'docs' and decision.suffix == '.md', 'Decision reference must be a committed Markdown record in docs/')
    return decision


def inspect(root, trusted=None):
    blockers = []
    def gate(label, fn):
        try:
            fn()
        except (ValueError, KeyError, OSError, TypeError, SyntaxError) as e:
            blockers.append(f'{label}: {e}')
    for n in NOTEBOOKS:
        gate(n, lambda n=n: check_notebook(safe_file(root, 'notebooks/' + n)))
    def frozen():
        for name, expected in frozen_hashes(root).items():
            rel = FROZEN_PROTOCOL if name == 'EXPERIMENT_PROTOCOL.md' else Path(name)
            require(digest(safe_file(root, rel)) == expected, f'Frozen input mismatch: {name}')
    gate('Frozen E3 inputs', frozen)
    def selection():
        idx = read(safe_file(root, AGGREGATED / 'combined_selection_manifest.json'))
        require(idx.get('official_test_access') is False and len(idx['entries']) == 6, 'Selection inventory mismatch')
        require(canonical_sha({k:v for k,v in idx.items() if k != 'note'}) == SELECTION_SHA, 'Canonical selection digest mismatch')
        require({(x['condition'], x['seed']) for x in idx['entries']} == {(c,s) for c in ('E3-DROPOUT','E3-AUG') for s in SEEDS}, 'Condition/seed mismatch')
        for i, e in enumerate(idx['entries']):
            require(e['archive_path'] == (CAMPAIGN / str(i) / 'run.zip').as_posix(), 'Unexpected run archive path')
            require(digest(safe_file(root, e['archive_path'])) == e['archive_sha256'], 'Original run archive mismatch')
        verify_manifest(root / AGGREGATED, root / AGGREGATED / 'sha256_manifest.json')
    gate('E3 archive and selection integrity', selection)
    gate('E3 restoration archive', lambda: require(digest(safe_file(root, E3_F1)) == F1_SHA, 'Restoration ZIP mismatch'))
    gate('E3 historical test archive', lambda: require(digest(safe_file(root, E3_TEST)) == TEST_SHA, 'Test ZIP mismatch'))
    gate('E3 acceptance', lambda: check_acceptance(root, trusted))
    def registry():
        with safe_file(root, 'experiment_results.csv').open(newline='', encoding='utf-8') as f:
            rows = list(csv.DictReader(f))
        require(len(rows) == 30 and len({r['experiment_id'] for r in rows}) == 30, 'Expected 30 unique experiment rows')
        for ex, count in [('1',3),('2',3),('3',6),('4',18)]:
            group = [r for r in rows if r['exercise'] == ex]
            require(len(group) == count, f'E{ex} run count mismatch')
            require(all(bool(r['test_accuracy']) == (ex != '4') and bool(r['generalisation_gap_pp']) == (ex != '4') for r in group), f'E{ex} held-out registry not reconciled')
    gate('Experiment registry', registry)
    return blockers


def build(root, output, trusted, e1_bundle, e2_bundle, source_ref):
    blockers = inspect(root, trusted)
    require(not blockers, 'Readiness blocked: ' + '; '.join(blockers))
    require(re.fullmatch(r'[0-9a-f]{40}', source_ref), 'Record reviewed source commit')
    require(output.name.endswith('_Submission_Audit_Candidate.zip') and not output.exists() and not output.is_relative_to(root), 'Use a new audit-candidate ZIP outside source')
    paths = {Path('notebooks') / n for n in NOTEBOOKS}
    paths.update(p.relative_to(root) for folder in ('src','tests') for p in (root / folder).rglob('*.py') if '__pycache__' not in p.parts)
    paths.update(Path(p) for p in ('EXPERIMENT_PROTOCOL.md','experiment_results.csv','requirements-portable-cpu.txt','requirements-colab-observed.txt','scripts/compare_baselines.py','docs/HELD_OUT_GROUP_DECISION_2026-12-06.md','docs/E3_E4_CONFIGURATION_FREEZE.md','docs/E3_F2_CSV_CHECKSUM_CORRECTION.md'))
    paths.update(Path('configs') / n for n in ('baseline.yaml','exercise2.yaml','exercise3.yaml','exercise4_depth.yaml','exercise4_width.yaml','splits/cifar10_split.json'))
    paths.update({FROZEN_PROTOCOL, RELEASE, ACCEPTANCE, E3_F1, E3_TEST, check_acceptance(root, trusted)})
    paths.update(FROZEN_PROTOCOL if p == 'EXPERIMENT_PROTOCOL.md' else Path(p) for p in frozen_hashes(root))
    paths.add(CAMPAIGN / 'campaign.json')
    paths.update(CAMPAIGN / str(i) / n for i in range(6) for n in ('ack.json','permit.json','receipt.json','run.zip'))
    paths.update(AGGREGATED / n for n in ('aggregate_metrics.csv','epoch_metrics.csv','selected_metrics.csv','combined_selection_manifest.json','sha256_manifest.json'))
    for folder in ('results/training/E1_MLP/'+E1,'results/training/E2_CNN/'+E2,'results/training/E4_DEPTH/20261204T062554392727Z-e69f8cb3','results/training/E4_WIDTH/20261204T053754745235Z','results/test/E1_MLP/'+E1,'results/test/E2_CNN/'+E2,'results/analysis/E3_REGULARISATION/final_comparison'):
        require((root / folder).is_dir(), f'Missing evidence folder: {folder}')
        paths.update(p.relative_to(root) for p in (root / folder).rglob('*') if p.is_file() and p.suffix in {'.csv','.json','.md','.png','.svg'})
    with tempfile.TemporaryDirectory(prefix='pusl3123_final_audit_') as tmp:
        stage = Path(tmp) / 'PUSL3123_Submission_Audit_Candidate'
        stage.mkdir()
        for rel in sorted(paths):
            src = safe_file(root, rel)
            dst = stage / rel
            dst.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(src, dst)
        identities = {}
        for n in NOTEBOOKS:
            p = stage / 'notebooks' / n
            before = digest(p)
            p.write_text(json.dumps(normalise_ids(check_notebook(p)), indent=1, ensure_ascii=False)+'\n', encoding='utf-8')
            identities[n] = {'source_sha256':before,'package_sha256':digest(p)}
        add_verified_e1_bundle(e1_bundle, stage, e1_member_inventory(stage / 'notebooks' / NOTEBOOKS[0]))
        add_bundle(e2_bundle, E2, stage)
        shutil.copyfile(safe_file(root, 'docs/FINAL_SUBMISSION_README.md'), stage / 'README.md')
        state = {'status':'AUDIT_CANDIDATE_NOT_FOR_SUBMISSION','source_ref_reported':source_ref,'notebooks':identities,'final_submission_approved':False,'acceptance_sha256':trusted,'clean_execution':'NOT CHECKED','e1_original_bundle_sha256':digest(e1_bundle),'e2_original_bundle_sha256':digest(e2_bundle)}
        (stage / 'package_status.json').write_text(json.dumps(state, indent=2)+'\n')
        require(len(list(stage.rglob('*.ipynb'))) == 4, 'Exactly four notebooks required')
        manifest = {p.relative_to(stage).as_posix():digest(p) for p in sorted(stage.rglob('*')) if p.is_file()}
        (stage / 'sha256_manifest.json').write_text(json.dumps(manifest, indent=2)+'\n')
        output.parent.mkdir(parents=True, exist_ok=True)
        try:
            with zipfile.ZipFile(output, 'x', zipfile.ZIP_DEFLATED) as z:
                for p in sorted(stage.rglob('*')):
                    if p.is_file():
                        z.write(p, p.relative_to(stage.parent).as_posix())
            with zipfile.ZipFile(output) as z:
                base = stage.name + '/'
                require(z.testzip() is None and set(z.namelist()) == {base+n for n in manifest} | {base+'sha256_manifest.json'}, 'ZIP inventory mismatch')
                require(all(hashlib.sha256(z.read(base+n)).hexdigest() == h for n,h in manifest.items()), 'ZIP hash mismatch')
        except Exception:
            output.unlink(missing_ok=True)
            raise
        print(json.dumps({'status':state['status'],'manifest_entries':len(manifest),'archive_sha256':digest(output)}, indent=2))


if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--repo', required=True, type=Path)
    p.add_argument('--trusted-acceptance-sha256')
    p.add_argument('--output', type=Path)
    p.add_argument('--e1-bundle', type=Path)
    p.add_argument('--e2-bundle', type=Path)
    p.add_argument('--source-ref')
    a = p.parse_args()
    root = a.repo.resolve()
    blockers = inspect(root, a.trusted_acceptance_sha256)
    print(json.dumps({'status':'BLOCKED' if blockers else 'READY_TO_BUILD_AUDIT_CANDIDATE','blockers':blockers}, indent=2))
    if blockers:
        raise SystemExit(1)
    if a.output is not None:
        require(a.e1_bundle and a.e2_bundle and a.source_ref, 'Both original bundles and reviewed source ref required')
        build(root, a.output.resolve(), a.trusted_acceptance_sha256, a.e1_bundle, a.e2_bundle, a.source_ref)
