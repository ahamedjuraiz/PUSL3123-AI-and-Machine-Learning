"""Exercise the actual local coordinator with real synthetic exports; no CIFAR-10."""
import json
import os
import shutil
import subprocess
import sys
import zipfile
from pathlib import Path
import pytest
from src import e3_experiment as e3
from src import e3_schedule as schedule
from src.e3_provenance import export_committed

ROOT=Path(__file__).resolve().parents[1]


def test_release_lock(tmp_path, monkeypatch):
    monkeypatch.setattr(schedule,'FORMAL_RELEASED',False)
    with pytest.raises(ValueError,match='locked'):
        schedule.issue(tmp_path/'formal','train','a'*40,'b'*64,'E3-DROPOUT',42)
    with pytest.raises(ValueError,match='locked'):
        e3.execute(ROOT,tmp_path/'out',mode='train',single_run=('E3-DROPOUT',42))
    assert not list(tmp_path.iterdir())


def test_coordinated_transfers(tmp_path):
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
    script=r'''
import sys, json, shutil
from pathlib import Path
from src import e3_experiment as e3, e3_durable as d, e3_schedule as s
base=Path(sys.argv[1]); root=Path.cwd(); ledger=base/'ledger'
args=dict(source_archive=base/'source.zip',provenance_manifest=base/'source.json',trusted_manifest_digest=sys.argv[2],source_commit=sys.argv[3])
identity=e3.verify_run_source(root,**args)
def reject(fn):
    try: fn()
    except (ValueError,FileExistsError): return
    raise AssertionError('Unexpected acceptance')
def issue(c,seed): return s.issue(ledger,'preflight',identity['commit'],identity['manifest_sha256'],c,seed)
reject(lambda:issue('E3-AUG',42))
for index,(c,seed) in enumerate(s.KEYS):
    p,h=issue(c,seed); permit=s.read(p); out=base/permit['run_id']
    reject(lambda:issue(c,seed))
    if index+1<len(s.KEYS): reject(lambda:issue(*s.KEYS[index+1]))
    reject(lambda:e3.execute(root,out,single_run=(c,seed),permit_path=p,trusted_permit_digest='0'*64,**args))
    reject(lambda:e3.execute(root,base/'wrong-id',single_run=(c,seed),permit_path=p,trusted_permit_digest=h,**args))
    e3.execute(root,out,single_run=(c,seed),permit_path=p,trusted_permit_digest=h,**args)
    reject(lambda:e3.execute(root,out,single_run=(c,seed),permit_path=p,trusted_permit_digest=h,**args))
    a,r,rh=d.export_run(out,base/('export'+str(index)),identity,c,seed,permit_sha256=h)
    reject(lambda:s.acknowledge(ledger,c,seed,a,r,'0'*64))
    bad=base/'bad.zip'; bad.write_bytes(a.read_bytes()+b'bad')
    reject(lambda:s.acknowledge(ledger,c,seed,bad,r,rh))
    recovered=d.recover_run(a,r,rh,base/('recovered'+str(index)),identity,c,seed,permit_sha256=h)
    assert d.inventory(recovered)==d.inventory(out)
    ack,ah=s.acknowledge(ledger,c,seed,a,r,rh)
    assert s.sha(ack)==ah and s.sha(ack.parent/'run.zip')==s.sha(a)
    reject(lambda:s.acknowledge(ledger,c,seed,a,r,rh))
    reject(lambda:issue(c,seed))
    if index==0:
        stored=ack.parent/'run.zip'; raw=stored.read_bytes(); stored.write_bytes(raw+b'bad')
        reject(lambda:issue(*s.KEYS[1])); stored.write_bytes(raw)
assert len(list(ledger.glob('*/ack.json')))==6
assert e3.verify_run_source(root,**args)==identity
print('Six synthetic reservations, transfers and recoveries; acknowledgement chain and rejections passed')
'''
    compile(script,'<embedded>','exec')
    result=subprocess.run([sys.executable,'-B','-c',script,str(tmp_path),digest,commit],cwd=root,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),capture_output=True,text=True)
    assert result.returncode==0,result.stdout+result.stderr


def test_formal_wiring_mocked(tmp_path, monkeypatch):
    """Test formal control flow and evidence schema with mocks, not actual training."""
    from dataclasses import asdict
    from types import SimpleNamespace
    import torch
    from src import e3_durable as d
    from src.training import TrainingRun, EpochRecord, save_checkpoint
    from src.evaluation import ClassificationMetrics
    from src.utils import save_json
    identity=dict(commit='a'*40,manifest_sha256='b'*64,formal_training_authorised=True)
    monkeypatch.setattr(schedule,'FORMAL_RELEASED',True)  # test fixture only
    p,h=schedule.issue(tmp_path/'ledger','train',identity['commit'],identity['manifest_sha256'],'E3-DROPOUT',42)
    permit=schedule.read(p); out=tmp_path/permit['run_id']
    with pytest.raises(ValueError,match='Source release identity mismatch'):
        schedule.verify_permit(p,h,{**identity,'formal_training_authorised':False},'E3-DROPOUT',42,'train')
    args=dict(source_archive=tmp_path/'source.zip',provenance_manifest=tmp_path/'source.json',trusted_manifest_digest=identity['manifest_sha256'],source_commit=identity['commit'])
    monkeypatch.setattr(e3,'verify_run_source',lambda *a,**k: identity)
    monkeypatch.setattr(e3,'environment',lambda: {'mock':True})
    monkeypatch.setattr(e3,'check_formal_environment',lambda env: None)
    extracted=[]
    monkeypatch.setattr(e3,'extract_training',lambda a,b: extracted.append((a,b)))
    data=SimpleNamespace(train=range(45000),validation=range(5000),clean_train=range(45000),split=SimpleNamespace(split_id=e3.SPLIT_ID),mean=e3.MEAN,std=e3.STD)
    monkeypatch.setattr(e3,'prepare_cifar10',lambda *a,**k: data)
    calls=[]; original=e3.run_one
    def cpu_fixture(c,s,views,device,epochs,batch_size,folder,metadata):
        assert str(device)=='cuda' and epochs==10 and batch_size==128 and c=='E3-DROPOUT' and s==42
        calls.append((c,s))
        return original(c,s,views,torch.device('cpu'),epochs,batch_size,folder,metadata)
    monkeypatch.setattr(e3,'run_one',cpu_fixture)
    train=ClassificationMetrics(2.,.2,45000); val=ClassificationMetrics(2.1,.1,5000)
    def fake_fit(model,train_loader,val_loader,optimizer,device,*,epochs,checkpoint_path,history_path,metadata):
        assert len(train_loader.dataset)==45000 and len(val_loader.dataset)==5000
        result=TrainingRun(tuple(EpochRecord(i,train,val) for i in range(1,epochs+1)),1,60362,0.)
        save_checkpoint(checkpoint_path,model,optimizer,epoch=1,validation=val,metadata=metadata)
        save_json(history_path,{**asdict(result),'metadata':metadata})
        return result
    monkeypatch.setattr(e3,'fit',fake_fit)
    monkeypatch.setattr(e3,'evaluate_classifier',lambda model,loader,device: val if len(loader.dataset)==5000 else train)
    with pytest.raises(ValueError,match='single-run'):
        e3.execute(ROOT,out,mode='train',archive=tmp_path/'data.tar.gz',**args)
    with pytest.raises(ValueError,match='permit'):
        e3.execute(ROOT,out,mode='train',archive=tmp_path/'data.tar.gz',single_run=('E3-DROPOUT',42),**args)
    assert not extracted and not out.exists()
    e3.execute(ROOT,out,mode='train',archive=tmp_path/'data.tar.gz',single_run=('E3-DROPOUT',42),permit_path=p,trusted_permit_digest=h,**args)
    assert calls==[('E3-DROPOUT',42)] and len(extracted)==1
    assert d.read(out/'run_summary.json')['epoch_rows']==10
    with pytest.raises(ValueError): d.export_run(out,tmp_path/'bad',identity,'E3-DROPOUT',42)
    a,r,rh=d.export_run(out,tmp_path/'export',identity,'E3-DROPOUT',42,mode='train',permit_sha256=h)
    assert d.recover_run(a,r,rh,tmp_path/'restore',identity,'E3-DROPOUT',42,mode='train',permit_sha256=h)
    schedule.acknowledge(tmp_path/'ledger','E3-DROPOUT',42,a,r,rh)
    assert schedule.issue(tmp_path/'ledger','train',identity['commit'],identity['manifest_sha256'],'E3-DROPOUT',123)


def test_formal_environment_gate(monkeypatch):
    from types import SimpleNamespace
    env={'gpu':'Tesla T4','cuda':'13.0','packages':{'torch':'2.14.1+cu130','torchvision':'0.29.1+cu130','numpy':'2.4.6'}}
    monkeypatch.delenv('CUBLAS_WORKSPACE_CONFIG',raising=False)
    with pytest.raises(ValueError,match='workspace'): e3.check_formal_environment(env)
    monkeypatch.setenv('CUBLAS_WORKSPACE_CONFIG',':4096:8')
    with pytest.raises(ValueError,match='GPU/core'): e3.check_formal_environment({**env,'gpu':'CPU'})
    monkeypatch.setattr(subprocess,'run',lambda *a,**k: SimpleNamespace(returncode=1,stdout='ipython requires jedi',stderr=''))
    with pytest.raises(ValueError,match='Dependency check failed'): e3.check_formal_environment(env)
    monkeypatch.setattr(subprocess,'run',lambda *a,**k: SimpleNamespace(returncode=0,stdout='No broken requirements found.',stderr=''))
    e3.check_formal_environment(env)
    assert env['pip_check_returncode']==0
