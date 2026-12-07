"""Exercise the provenance gate in an isolated, freshly extracted Git fixture."""
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import zipfile

from src import e3_experiment as e3
from src.e3_provenance import export_committed

ROOT = Path(__file__).resolve().parents[1]


def test_runner_provenance_gate(tmp_path):
    repo = tmp_path/'repo'
    shutil.copytree(ROOT/'src', repo/'src', ignore=shutil.ignore_patterns('__pycache__'))
    for name in [*e3.FROZEN_SOURCE_HASHES, 'experiment_results.csv', 'notebooks/Exercise_3_Regularisation.ipynb']:
        dst = repo/name
        dst.parent.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(ROOT / ("provenance/e3_frozen/EXPERIMENT_PROTOCOL.md" if name == "EXPERIMENT_PROTOCOL.md" else name), dst)
    # Preserve the original committed CSV bytes, including existing CRLF.
    (repo/'.gitattributes').write_text('results/training/** -text\n')
    def git(*args):
        subprocess.run(['git','-C',str(repo),*args], check=True, capture_output=True)
    git('init'); git('config','user.name','Fixture'); git('config','user.email','fixture@example.invalid')
    git('config','core.autocrlf','true')
    git('add','.'); git('commit','-m','fixture')
    archive, manifest = tmp_path/'source.zip', tmp_path/'source.json'
    digest = export_committed(repo, archive, manifest)
    commit = json.loads(manifest.read_text())['commit']
    extracted = tmp_path/'extracted'
    with zipfile.ZipFile(archive) as z:
        z.extractall(extracted)
    script = '''
import json, sys
from pathlib import Path
from src import e3_experiment as e3
root=Path.cwd(); base=Path(sys.argv[1]); archive=base/'source.zip'; m=base/'source.json'
args=dict(source_archive=archive,provenance_manifest=m,trusted_manifest_digest=sys.argv[2],source_commit=sys.argv[3])
def reject(label, changes=None, mode='provenance', root_arg=root, output=None):
    options=dict(args); options.update(changes or {})
    output=output or base/label
    try: e3.execute(root_arg,output,mode=mode,**options)
    except ValueError: pass
    else: raise AssertionError('Accepted '+label)
    assert not output.exists(), label
# Verified synthetic preflight binds provenance to every checkpoint without real data.
pre=e3.execute(root,base/'preflight',mode='preflight',**args)
import torch
identity=json.loads((pre/'source_provenance.json').read_text())
assert identity['commit']==args['source_commit']
for name in ('configuration.json','selection_manifest.json','run_summary.json'):
    assert json.loads((pre/name).read_text())['source_provenance_sha256']==e3.digest_json(identity)
for condition in e3.CONDITIONS:
    state=torch.load(pre/condition/'42'/'selected.pt',map_location='cpu',weights_only=True)
    assert state['metadata']['source_provenance']==identity
assert json.loads((pre/'sha256_manifest.json').read_text())==e3.manifest(pre)
# A provenance-only execution must never call optimisation or dataset extraction.
def forbidden(*a,**k): raise AssertionError('Training/data access in provenance audit')
e3.run_one=forbidden; e3.extract_training=forbidden
out=e3.execute(root,base/'valid',mode='provenance',**args)
from src import e3_schedule as schedule
assert json.loads((out/'source_provenance.json').read_text())['formal_training_authorised'] is schedule.FORMAL_RELEASED
assert json.loads((out/'sha256_manifest.json').read_text())==e3.manifest(out)
reject('wrong-digest',{'trusted_manifest_digest':'0'*64})
reject('wrong-commit',{'source_commit':'0'*40})
reject('missing-manifest',{'provenance_manifest':None})
reject('missing-archive',{'source_archive':None})
reject('inside',output=root/'inside')
reject('train-without-permit',mode='train'); reject('evaluate-locked',mode='evaluate')
p=root/'configs/exercise3.yaml'; original=p.read_bytes()
p.write_bytes(original+b'\\n# changed\\n'); reject('modified'); p.write_bytes(original)
p.unlink(); reject('missing'); p.write_bytes(original)
p=root/'extra.py'; p.write_text(''); reject('extra'); p.unlink()
# Even a verified manifest must not permit imported project code from another tree.
old=e3.__file__; e3.__file__=str(base/'foreign.py'); reject('foreign-module'); e3.__file__=old
# A trusted archive with different frozen bytes is not enough to pass the freeze gate.
old=e3.FROZEN_SOURCE_HASHES.copy(); e3.FROZEN_SOURCE_HASHES['configs/exercise3.yaml']='0'*64
reject('freeze-mismatch'); e3.FROZEN_SOURCE_HASHES=old
try: e3.execute(root,out,mode='provenance',**args)
except FileExistsError: pass
else: raise AssertionError('Overwrite accepted')
print('Provenance gate positive, negative and lock checks passed')
'''
    env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
    result = subprocess.run([sys.executable,'-B','-c',script,str(tmp_path),digest,commit], cwd=extracted, env=env, text=True, capture_output=True)
    assert result.returncode == 0, result.stdout+result.stderr

    # A newly committed configuration change must fail even with matching trust anchors.
    with (repo/'configs/exercise3.yaml').open('ab') as f:
        f.write(b'\n# changed frozen bytes\n')
    git('add','.'); git('commit','-m','changed config fixture')
    changed_archive, changed_manifest = tmp_path/'changed.zip', tmp_path/'changed.json'
    changed_digest = export_committed(repo, changed_archive, changed_manifest)
    changed_commit = json.loads(changed_manifest.read_text())['commit']
    changed_root = tmp_path/'changed_root'
    with zipfile.ZipFile(changed_archive) as z:
        z.extractall(changed_root)
    probe = """
import sys
from pathlib import Path
from src.e3_experiment import execute
base=Path(sys.argv[1]); out=base/'changed_out'
try:
    execute(Path.cwd(),out,mode='provenance',source_archive=base/'changed.zip',provenance_manifest=base/'changed.json',trusted_manifest_digest=sys.argv[2],source_commit=sys.argv[3])
except ValueError as e:
    assert 'Frozen source bytes mismatch' in str(e), str(e)
else:
    raise AssertionError('Changed frozen configuration accepted')
assert not out.exists()
"""
    result = subprocess.run([sys.executable,'-B','-c',probe,str(tmp_path),changed_digest,changed_commit], cwd=changed_root, env=env, text=True, capture_output=True)
    assert result.returncode == 0, result.stdout+result.stderr
