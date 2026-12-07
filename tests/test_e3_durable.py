"""Single-run export/recovery with a genuine committed synthetic fixture."""
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path

from src import e3_experiment as e3
from src.e3_provenance import export_committed

ROOT=Path(__file__).resolve().parents[1]


def test_durable_roundtrip(tmp_path):
    repo=tmp_path/'repo'
    shutil.copytree(ROOT/'src',repo/'src',ignore=shutil.ignore_patterns('__pycache__'))
    for name in [*e3.FROZEN_SOURCE_HASHES,'experiment_results.csv','notebooks/Exercise_3_Regularisation.ipynb']:
        dst=repo/name; dst.parent.mkdir(parents=True,exist_ok=True); shutil.copyfile(ROOT / ("provenance/e3_frozen/EXPERIMENT_PROTOCOL.md" if name == "EXPERIMENT_PROTOCOL.md" else name), dst)
    (repo/'.gitattributes').write_text('results/training/** -text\n')
    def git(*args): subprocess.run(['git','-C',str(repo),*args],check=True,capture_output=True)
    git('init');git('config','user.name','Fixture');git('config','user.email','fixture@example.invalid');git('config','core.autocrlf','false');git('add','.');git('commit','-m','fixture')
    archive,manifest=tmp_path/'source.zip',tmp_path/'source.json'
    digest=export_committed(repo,archive,manifest); commit=json.loads(manifest.read_text())['commit']
    root=tmp_path/'extracted'
    with zipfile.ZipFile(archive) as z:z.extractall(root)
    script='''
import sys, shutil, json
from pathlib import Path
from src import e3_experiment as e3
from src import e3_durable as d
base=Path(sys.argv[1]); root=Path.cwd()
args=dict(source_archive=base/'source.zip',provenance_manifest=base/'source.json',trusted_manifest_digest=sys.argv[2],source_commit=sys.argv[3])
identity=e3.verify_run_source(root,**args)
def reject(fn):
    try: fn()
    except (ValueError,FileExistsError): return
    raise AssertionError('Unexpected acceptance')
reject(lambda:e3.execute(root,base/'invalid',single_run=('E3-BASE',42),**args))
reject(lambda:e3.execute(root,base/'untrusted',single_run=('E3-AUG',42)))
reject(lambda:e3.execute(root,base/'locked',mode='train',single_run=('E3-AUG',42),**args))
for condition,seed in [('E3-DROPOUT',42),('E3-AUG',123)]:
    out=e3.execute(root,base/condition,single_run=(condition,seed),**args)
    a,r,h=d.export_run(out,base/(condition+'-export'),identity,condition,seed)
    dest=base/(condition+'-recovered')
    assert d.recover_run(a,r,h,dest,identity,condition,seed)==dest
    assert d.inventory(out)==d.inventory(dest)
    reject(lambda:d.export_run(out,a.parent,identity,condition,seed))
    reject(lambda:d.recover_run(a,r,h,dest,identity,condition,seed))
    reject(lambda:d.recover_run(a,r,'0'*64,base/'bad-receipt',identity,condition,seed))
    reject(lambda:d.recover_run(a,r,h,base/'wrong-seed',identity,condition,2026))
    bad=base/'tampered.zip';bad.write_bytes(a.read_bytes()+b'bad')
    reject(lambda:d.recover_run(bad,r,h,base/'bad-archive',identity,condition,seed))
    (out/'run_summary.json').unlink()
    reject(lambda:d.export_run(out,base/'incomplete',identity,condition,seed))
    assert not (base/'incomplete').exists()
print('Two single-run round trips and rejection checks passed')
'''
    result=subprocess.run([sys.executable,'-B','-c',script,str(tmp_path),digest,commit],cwd=root,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True)
    assert result.returncode==0,result.stdout+result.stderr
