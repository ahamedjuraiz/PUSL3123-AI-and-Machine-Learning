#!/usr/bin/env python3
"""Audit the extracted PUSL3123 submission candidate, never train on official data.

Default creates an isolated environment with the pinned CPU dependencies. An
existing-environment check is deliberately labelled partial, not final approval.
"""
import argparse
import ast
import csv
import hashlib
import json
import math
import os
from pathlib import Path, PurePosixPath
import re
import shutil
import stat
import subprocess
import sys
import traceback
import zipfile

REVIEWED_SOURCE = '8a3c9b298405d6414fcc9acf6fe1710b26aa74a4'
ACCEPTANCE = '99f667c05ef78a0ebebff866f8644e087916fc45fa0134fcb1049bc755616c47'
REQUIREMENTS = '3518ea1ce2cad8d3903c17dbfe41b7d4b2b3ebff402e578ecac03938a4a9c329'
E1_RUN = '20261203T191855404613Z'
E2_RUN = '20261203T192959262391Z'
E2_BUNDLE = 'd495c89af1c5387984abbed3820d2e37d2771aab272bdaefe1febbb7e5854ce5'
E2_MEMBER_MANIFEST = '0777630995d2d9779efcb5b22e32b79da6651dd58aef9453ac52c2c6acf95293'
E1_BUNDLES = {'3722dbb3e713a54571939ddc36b8e6900a59bb60b5f19fc92fbf66f0f1b9c4a8', '68d0865a61c020e218b4465d9e69ca650ae23dabf467d6a985da8285ac47de9a'}
# Name, original raw SHA-256, ordered cell type/source SHA-256, code-cell count, output folder.
NOTEBOOKS = {
 'E1': ('Exercise_1_MLP_Submission.ipynb','0d056d5f7297c90a3eaa2cf989e738e5cf0d151c118bd27113fdc174d99ec99c','a058102b0e073baa69f161ca9ac9ea80e7aec0a72960592df4b8115aaf271105',7,'e1_reproduction_outputs'),
 'E2': ('Exercise_2_CNN_Portable.ipynb','b94c70c80ffc645b4d10ec8195d3b6b1d8cbdba3de016770f5a6005ede9b5f1d','b32868e8d121c2c17406512c698e6d59a218b5d6a70f1c1dc7600fe0d281e2de',15,'e2_reproduction_outputs'),
 'E3': ('Exercise_3_Regularisation.ipynb','8e165bf14a537261662bb06363dcfd5c10a56edd0bfe43bba768d2079892bdf8','05f8ee5171136ebfbec75e43b6fa6ff5ae95bb56e0cc35ed3b973d36ff672ed1',31,None),
 'E4': ('Exercise_4_Width_and_Depth.ipynb','afda9e4dca55e81215526de0b333b1a43a187f017392d44d07b698143097eb04','39fbde8fb90d3e3e021ee6fea946a5d675068bef6d3f13e5b8a049c0a3b1f4d5',6,'e4_reproduction_outputs'),
}
MODES = ('reproduce_results','preflight')
ROOT_NAME = 'PUSL3123_Submission_Audit_Candidate'
KERNEL = 'pusl3123-isolated'
LAUNCHER = '''from ipykernel.kernelapp import IPKernelApp\nfrom ipykernel.ipkernel import IPythonKernel\nclass AuditKernelApp(IPKernelApp):\n    def load_config_file(self, *args, **kwargs):\n        pass\n    def init_extensions(self):\n        pass\n    def init_code(self):\n        pass\nAuditKernelApp.launch_instance(kernel_class=IPythonKernel)\n'''


def require(ok, msg):
    if not ok:
        raise RuntimeError(msg)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def digest(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, obj):
    Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False,allow_nan=False)+'\n',encoding='utf-8')


def safe_name(name):
    p=PurePosixPath(name)
    require(bool(name) and not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name and p.as_posix()==name,'Unsafe path: '+name)
    return p


def payloads(root):
    return {p.relative_to(root).as_posix():p for p in root.rglob('*') if p.is_file()}


def verify_manifest(root, *, nested=False):
    root=Path(root).resolve(); m=read(root/'sha256_manifest.json')
    actual={k:p for k,p in payloads(root).items() if (p.name!='sha256_manifest.json' if nested else k!='sha256_manifest.json')}
    require(isinstance(m,dict) and m and set(m)==set(actual),'Manifest inventory mismatch: '+str(root))
    for n,h in m.items():
        safe_name(n); p=actual[n]
        require(not p.is_symlink() and p.resolve().is_relative_to(root) and digest(p)==h,'Manifest hash mismatch: '+n)
    return len(m)


def unpack(archive, destination, expected):
    require(re.fullmatch(r'[0-9a-f]{64}',expected or '') and digest(archive)==expected,'Candidate SHA-256 does not match separately supplied checksum')
    root=destination/ROOT_NAME
    require(not root.exists(),'Extraction directory must be new')
    with zipfile.ZipFile(archive) as z:
        entries=z.infolist(); names=[]
        for i in entries:
            p=safe_name(i.filename.rstrip('/'))
            require(p.parts[0]==ROOT_NAME and not stat.S_ISLNK(i.external_attr>>16),'Unexpected ZIP root or symlink')
            names.append(p.as_posix().casefold())
        require(len(set(names))==len(names) and z.testzip() is None,'Duplicate entries or ZIP CRC failure')
        files={i.filename for i in entries if not i.is_dir()}
        manifest=ROOT_NAME+'/sha256_manifest.json'
        m=json.loads(z.read(manifest))
        require(files=={ROOT_NAME+'/'+n for n in m}|{manifest},'ZIP inventory differs from manifest')
        for n,h in m.items():
            safe_name(n); require(sha(z.read(ROOT_NAME+'/'+n))==h,'ZIP member digest differs: '+n)
        z.extractall(destination)
    verify_manifest(root)
    return root


def cell_source(c):
    s=c['source']; return ''.join(s) if isinstance(s,list) else s


def source_digest(nb):
    return sha(json.dumps([[c['cell_type'],cell_source(c)] for c in nb['cells']],ensure_ascii=False,separators=(',',':')).encode('utf-8'))


def e1_inventory(nb):
    lines=[line.strip() for c in nb['cells'] if c['cell_type']=='code' for line in cell_source(c).splitlines()]
    match=[x for x in lines if x.startswith('original_hashes = json.loads(')]
    require(len(match)==1,'E1 original inventory missing')
    return json.loads(ast.literal_eval(match[0].removeprefix('original_hashes = json.loads(').removesuffix(')')))


def check_members(root, inventory, extra=()):
    files=payloads(root); require(set(files)==set(inventory)|set(extra),'Original checkpoint inventory mismatch')
    for n,h in inventory.items():
        safe_name(n); require(digest(files[n])==h,'Original checkpoint member mismatch: '+n)
    return len(inventory)


def check_package(root, source_ref=REVIEWED_SOURCE):
    status=read(root/'package_status.json')
    require(status.get('status')=='AUDIT_CANDIDATE_NOT_FOR_SUBMISSION' and status.get('final_submission_approved') is False,'Not a guarded audit candidate')
    require(status.get('source_ref_reported')==source_ref,'Unexpected reviewed source revision')
    require(status.get('acceptance_sha256')==ACCEPTANCE and digest(root/'configs/e3_existing_test_acceptance_2026-12-07.json')==ACCEPTANCE,'Acceptance identity mismatch')
    require(status.get('e1_original_bundle_sha256') in E1_BUNDLES and status.get('e2_original_bundle_sha256')==E2_BUNDLE,'Original archive identity mismatch')
    require(digest(root/'requirements-portable-cpu.txt')==REQUIREMENTS,'Dependency pin file changed')
    require({p.relative_to(root).as_posix() for p in root.rglob('*.ipynb')}=={'notebooks/'+s[0] for s in NOTEBOOKS.values()},'Expected exactly four named notebooks')
    require(set(status['notebooks'])=={s[0] for s in NOTEBOOKS.values()},'Notebook status inventory mismatch')
    counts={}
    for ex,(name,raw_sha,content_sha,count,_) in NOTEBOOKS.items():
        p=root/'notebooks'/name; n=read(p); identity=status['notebooks'][name]
        require(identity['source_sha256']==raw_sha and identity['package_sha256']==digest(p),'Notebook raw identity mismatch: '+ex)
        require(source_digest(n)==content_sha,'Packaged notebook source changed: '+ex)
        ids=[c.get('id','') for c in n['cells']]
        require(n['nbformat']==4 and n['nbformat_minor']>=5 and len(ids)==len(set(ids)) and all(re.fullmatch(r'[A-Za-z0-9_-]{1,64}',x) for x in ids),'Invalid notebook cell IDs: '+ex)
        code=[c for c in n['cells'] if c['cell_type']=='code']; require(len(code)==count,'Code cell count mismatch')
        for c in code: compile(cell_source(c),name,'exec')
        configure(n,'reproduce_results',None)
        counts[ex]=count
    inv=e1_inventory(read(root/'notebooks'/NOTEBOOKS['E1'][0])); require(len(inv)==23,'E1 checkpoint count')
    e1=check_members(root/'checkpoints'/E1_RUN,inv)
    e2_root=root/'checkpoints'/E2_RUN; p=e2_root/'artifact_manifest.json'
    require(digest(p)==E2_MEMBER_MANIFEST,'E2 original member manifest changed')
    m=read(p); require(len(m)==25,'E2 checkpoint count'); e2=check_members(e2_root,m,('artifact_manifest.json',))
    return {'notebook_code_cells':counts,'E1_original_member_hashes':e1,'E2_original_member_hashes':e2,'source_ref':source_ref}


def configure(nb,mode,e3_parent):
    require(mode in MODES,'Unsafe audit mode')
    cells=[c for c in nb['cells'] if c['cell_type']=='code']; first=cells[0]
    original=cell_source(first)
    updated,n=re.subn(r'(?m)^MODE\s*=\s*"reproduce_results"',f'MODE = "{mode}"',original)
    require(n==1,'Expected one safe default MODE')
    for name in ('CONFIRM_TRAIN','CONFIRM_NEW_HELDOUT','LOAD_DEVELOPMENT_DATA'):
        if re.search(r'(?m)^'+name+r'\s*=',original):
            require(re.search(r'(?m)^'+name+r'\s*=\s*False\b',original),'Unsafe flag: '+name)
    for name in ('ARCHIVE_PATH','CIFAR_ARCHIVE','TRAIN_APPROVAL','DATA_ROOT'):
        if re.search(r'(?m)^'+name+r'\s*=',original):
            require(re.search(r'(?m)^'+name+r'\s*=\s*None\b',original),'Unexpected real-data input: '+name)
    if e3_parent is not None:
        updated,n=re.subn(r'(?m)^OUTPUT_PARENT\s*=\s*None\b','OUTPUT_PARENT = '+repr(str(e3_parent)),updated)
        require(n==1,'Expected E3 isolated output parent')
    first['source']=updated
    # nbformat.from_dict does not rejoin JSON line arrays; normalise to text.
    for c in nb['cells']:
        c['source']=cell_source(c)
    for c in cells:
        c['outputs']=[]; c['execution_count']=None
    return nb


def rows(path):
    with Path(path).open(newline='',encoding='utf-8') as f: return list(csv.DictReader(f))


def compare_rows(actual,expected,keys,fields):
    def key(r): return tuple(r[k] for k in keys)
    a={key(r):r for r in actual}; b={key(r):r for r in expected}
    require(len(a)==len(actual) and len(b)==len(expected) and set(a)==set(b),'Numerical comparison inventory mismatch')
    count=0
    for k,x in a.items():
        for field in fields:
            y=b[k][field]; v=x[field]
            if y=='': require(v=='','Unexpected test metric: '+field)
            else: require(math.isclose(float(v),float(y),rel_tol=1e-10,abs_tol=1e-10),'Numerical mismatch: '+str(k)+' '+field)
            count+=1
    return count


def original_numbers(ex,run,root):
    base_fields=('selected_epoch','train_loss','validation_loss','validation_accuracy','clean_train_accuracy','test_accuracy','generalisation_gap_pp','trainable_parameters','training_seconds','clean_train_loss','test_loss')
    e1=root/'results/test/E1_MLP'/E1_RUN/'selected_metrics.csv'; e2=root/'results/test/E2_CNN'/E2_RUN/'heldout/selected_metrics.csv'
    if ex=='E1': return compare_rows(rows(run/'heldout_selected_metrics.csv'),rows(e1),('seed',),base_fields)
    if ex=='E2':
        p=run/'original_official_comparison'
        return compare_rows(rows(p/'mlp_selected_metrics.csv'),rows(e1),('seed',),base_fields)+compare_rows(rows(p/'cnn_selected_metrics.csv'),rows(e2),('seed',),base_fields)
    if ex=='E3':
        return compare_rows(rows(run/'final_comparison/per_seed_results.csv'),rows(root/'results/analysis/E3_REGULARISATION/final_comparison/per_seed_results.csv'),('condition','seed'),('selected_epoch','clean_train_accuracy','validation_accuracy','test_accuracy','generalisation_gap_pp','test_loss','validation_loss','trainable_parameters','train_validation_gap_pp'))
    expected=rows(root/'results/training/E4_WIDTH/20261204T053754745235Z/selected_metrics.csv')+rows(root/'results/training/E4_DEPTH/20261204T062554392727Z-e69f8cb3/selected_metrics.csv')
    return compare_rows(rows(run/'selected_metrics.csv'),expected,('condition','seed'),('selected_epoch','train_loss','validation_loss','validation_accuracy','clean_train_accuracy','test_accuracy','generalisation_gap_pp','trainable_parameters','epoch_final_train_loss','epoch_final_validation_accuracy','macs_per_image'))


def verify_status(ex,mode,run):
    if ex=='E3':
        if mode=='preflight':
            s=read(run/'synthetic/run_summary.json'); require(s['mode']=='preflight' and s['completed'] and s['run_count']==2 and s['epoch_rows']==4 and s['official_test_access'] is False,'E3 synthetic status mismatch'); return s
        require(len(rows(run/'selected_metrics.csv'))==6 and len(rows(run/'epoch_metrics.csv'))==60 and len(rows(run/'final_comparison/per_seed_results.csv'))==9,'E3 original inventory mismatch')
        return {'mode':mode,'status':'complete','selected_rows':6,'epoch_rows':60,'comparison_rows':9,'test_partition_evaluated':False}
    s=read(run/'run_status.json'); require(s.get('status')=='complete' and s.get('mode')==mode and s.get('test_partition_evaluated') is False,'Unexpected run status')
    if ex=='E1':
        require(s.get('selected_rows')==(3 if mode=='reproduce_results' else 2) and s.get('epoch_rows')==(30 if mode=='reproduce_results' else 4),'E1 run counts')
        if mode=='reproduce_results': require(s.get('original_heldout_evidence_reproduced') is True and s.get('heldout_selected_rows')==3 and s.get('heldout_aggregate_rows')==9,'E1 held-out replay missing')
    if ex=='E2':
        require(s.get('original_selected_records')==6 and s.get('original_epoch_records')==60,'E2 original counts')
        if mode=='reproduce_results': require(s.get('original_official_evidence_reproduced') is True and s.get('official_aggregate_rows')==18 and s.get('official_paired_rows')==3,'E2 held-out replay missing')
        else: require(s.get('selected_records')==2 and s.get('epoch_records')==4,'E2 synthetic counts')
    if ex=='E4': require(s.get('selected_rows')==(18 if mode=='reproduce_results' else 12) and s.get('epoch_rows')==(180 if mode=='reproduce_results' else 24) and s.get('aggregate_rows')==60,'E4 counts')
    return s


def run_case(ex,mode,root,case):
    import nbformat
    from nbclient import NotebookClient
    name,_,_,count,output=NOTEBOOKS[ex]; original=root/'notebooks'/name
    case.mkdir(parents=True,exist_ok=False); out=case/'runs' if ex=='E3' else case/output
    expected=configure(read(original),mode,out if ex=='E3' else None)
    nb=nbformat.from_dict(expected); nbformat.validate(nb)
    try:
        NotebookClient(nb,timeout=1200,startup_timeout=90,kernel_name=KERNEL,resources={'metadata':{'path':str(root if ex=='E3' else case)}},allow_errors=False).execute()
    finally: nbformat.write(nb,case/'executed.ipynb')
    code=[c for c in nb.cells if c.cell_type=='code']
    require(len(code)==count and [c.execution_count for c in code]==list(range(1,count+1)),'Incomplete or non-fresh execution counts')
    require(source_digest(nb)==source_digest(expected),'Executed source changed')
    require(not any(o.output_type=='error' for c in code for o in c.outputs),'Recorded notebook error')
    runs=list(out.iterdir()); require(len(runs)==1 and runs[0].is_dir(),'Expected one new output run')
    run=runs[0]; hashes=verify_manifest(run,nested=ex=='E3'); inner=0
    if ex=='E3':
        text='\n'.join(str(o.get('text','')) for c in code for o in c.outputs if o.output_type=='stream')
        require('Official test partition accessed: NO' in text,'E3 completion/no-test marker absent')
        for p in run.rglob('sha256_manifest.json'):
            if p.parent!=run: inner+=verify_manifest(p.parent,nested=True)
    status=verify_status(ex,mode,run)
    numbers=original_numbers(ex,run,root) if mode=='reproduce_results' else 0
    return {'exercise':ex,'mode':mode,'status':'PASS','executed_cells':count,'output_hashes':hashes,'nested_output_hashes':inner,'numerical_checks':numbers,'run_status':status,'executed_notebook_sha256':digest(case/'executed.ipynb')}


def isolated_environment(base,python):
    base.mkdir(parents=True,exist_ok=False); launcher=base/'launcher.py'; launcher.write_text(LAUNCHER,encoding='utf-8')
    data=base/'data'; spec=data/'kernels'/KERNEL; spec.mkdir(parents=True)
    write(spec/'kernel.json',{'argv':[str(python),str(launcher),'-f','{connection_file}'],'display_name':'PUSL3123 isolated CPU','language':'python'})
    env=dict(os.environ)
    for key in ('PYTHONPATH','PYTHONHOME','JUPYTER_CONFIG_PATH'): env.pop(key,None)
    for key,d in [('JUPYTER_CONFIG_DIR','config'),('IPYTHONDIR','ipython')]:
        p=base/d; p.mkdir(); env[key]=str(p)
    env.update(JUPYTER_PATH=str(data),JUPYTER_NO_CONFIG='1',PYTHONNOUSERSITE='1',PYTHONDONTWRITEBYTECODE='1',CUDA_VISIBLE_DEVICES='',OMP_NUM_THREADS='2',MKL_NUM_THREADS='2',MPLBACKEND='Agg')
    return env


def command(args,log,env=None,cwd=None,stream=False):
    print('Running:',Path(str(args[0])).name,' '.join(map(str,args[1:4])),flush=True)
    with Path(log).open('w',encoding='utf-8') as f:
        f.write('Command: '+repr(list(map(str,args)))+'\n'); f.flush()
        if stream:
            with subprocess.Popen(list(map(str,args)),cwd=cwd,env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True,bufsize=1) as p:
                for line in p.stdout:
                    print(line,end='',flush=True); f.write(line); f.flush()
                return p.wait()
        p=subprocess.run(list(map(str,args)),cwd=cwd,env=env,stdout=f,stderr=subprocess.STDOUT)
    return p.returncode


def environment_record(root):
    from importlib.metadata import version
    packages={'torch':'2.10.0+cpu','torchvision':'0.25.0+cpu'}
    for l in (root/'requirements-portable-cpu.txt').read_text().splitlines():
        if '==' in l and not l.startswith('#'):
            k,v=l.split('==',1); packages[k]=v
    actual={k:version(k) for k in packages}
    require(actual==packages,'Installed dependency versions differ from pins: '+str(actual))
    require(sys.version_info[:2]==(3,13),'Use Python 3.13')
    return {'python':sys.version,'packages':actual,'executable':sys.executable}


def worker(root,evidence):
    import nbformat
    from nbclient import NotebookClient
    write(evidence/'environment.json',environment_record(root))
    nb=nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell('import torch, torchvision\nassert not torch.cuda.is_available()\nprint("KERNEL PASS")')])
    NotebookClient(nb,timeout=60,startup_timeout=60,kernel_name=KERNEL).execute()
    require('KERNEL PASS' in nb.cells[0].outputs[0].text,'Isolated kernel smoke check failed')
    nbformat.write(nb,evidence/'kernel_smoke.ipynb')
    result=[]
    pytest_code=command([sys.executable,'-B','-m','pytest','-q','-p','no:cacheprovider'],evidence/'shared_pytest.log',cwd=root)
    write(evidence/'shared_pytest_status.json',{'exit_code':pytest_code})
    for ex in NOTEBOOKS:
        for mode in MODES:
            try: item=run_case(ex,mode,root,evidence/(ex+'_'+mode))
            except Exception as exc: item={'exercise':ex,'mode':mode,'status':'FAIL','error':str(exc),'traceback':traceback.format_exc()}
            result.append(item); write(evidence/'execution_results.json',result); print(ex,mode,item['status'],flush=True)
    verify_manifest(root)
    return 0 if pytest_code==0 and len(result)==8 and all(x['status']=='PASS' for x in result) else 1


def audit(args):
    out=args.output.resolve(); require(not out.exists(),'Audit output directory must be new'); out.mkdir(parents=True)
    evidence=out/'evidence'; evidence.mkdir(); state={'status':'FAIL','source_ref':args.source_ref,'candidate_sha256':args.expected_sha256,'requested_clean_install':not args.existing_env,'fresh_install_completed':False,'submission_approved':False}
    try:
        root=unpack(args.archive.resolve(),out/'extracted',args.expected_sha256); state['package_manifest_entries']=verify_manifest(root); state.update(check_package(root,args.source_ref))
        print('Package integrity and pinned notebook source PASS',flush=True)
        if args.existing_env: py=Path(sys.executable).resolve()
        else:
            require(sys.version_info[:2]==(3,13),'Fresh install requires Python 3.13 host')
            v=out/'venv'; require(command([sys.executable,'-m','venv','--without-pip',v],evidence/'01_venv.log')==0,'Virtual environment creation failed')
            py=v/('Scripts/python.exe' if os.name=='nt' else 'bin/python')
            require(command([sys.executable,'-m','pip','--python',py,'install','pip'],evidence/'02_pip.log')==0,'Isolated pip bootstrap failed')
            require(command([py,'-m','pip','install','--index-url','https://download.pytorch.org/whl/cpu','torch==2.10.0+cpu','torchvision==0.25.0+cpu'],evidence/'03_torch.log')==0,'CPU PyTorch install failed')
            require(command([py,'-m','pip','install','-r',root/'requirements-portable-cpu.txt'],evidence/'04_dependencies.log')==0,'Dependency installation failed')
            state['fresh_install_completed']=True
        env=isolated_environment(out/'kernel',py); shutil.copyfile(out/'kernel/launcher.py',evidence/'kernel_launcher.py')
        require(command([py,'-m','pip','check'],evidence/'05_pip_check.log',env=env)==0,'Dependency conflicts')
        require(command([py,'-m','pip','freeze'],evidence/'06_resolved_dependencies.log',env=env)==0,'Dependency inventory failed')
        rc=command([py,'-B',Path(__file__).resolve(),'--worker',root,evidence],evidence/'07_execution.log',env=env,stream=True)
        if (evidence/'execution_results.json').is_file(): state['cases']=read(evidence/'execution_results.json')
        require(rc==0,'One or more execution, dependency, shared test or source integrity checks failed; see evidence')
        state['status']='PASS_EXISTING_ENV_ONLY' if args.existing_env else 'PASS_CLEAN_EXTRACTED_EXECUTION'
    except Exception as exc:
        state.update(error=str(exc),traceback=traceback.format_exc())
    write(evidence/'audit_status.json',state)
    shutil.copyfile(Path(__file__).resolve(),evidence/'audit_final_submission.py')
    m={n:digest(p) for n,p in payloads(evidence).items()}; write(evidence/'sha256_manifest.json',m)
    zip_path=out/'PUSL3123_Final_Execution_Evidence.zip'
    with zipfile.ZipFile(zip_path,'x',zipfile.ZIP_DEFLATED) as z:
        for n,p in sorted(payloads(evidence).items()): z.write(p,n)
    with zipfile.ZipFile(zip_path) as z:
        require(z.testzip() is None and set(z.namelist())==set(m)|{'sha256_manifest.json'} and all(sha(z.read(n))==h for n,h in m.items()),'Evidence archive integrity failure')
    print(json.dumps({'status':state['status'],'evidence':str(zip_path),'evidence_sha256':digest(zip_path),'case_statuses':[(x['exercise'],x['mode'],x['status']) for x in state.get('cases',[])],'error':state.get('error')},indent=2),flush=True)
    return 0 if state['status'].startswith('PASS_') else 1


if __name__=='__main__':
    if len(sys.argv)>1 and sys.argv[1]=='--worker': raise SystemExit(worker(Path(sys.argv[2]),Path(sys.argv[3])))
    p=argparse.ArgumentParser(description=__doc__); p.add_argument('archive',type=Path); p.add_argument('--expected-sha256',required=True); p.add_argument('--output',required=True,type=Path); p.add_argument('--source-ref',default=REVIEWED_SOURCE); p.add_argument('--existing-env',action='store_true',help='Diagnostic only, not clean install approval')
    raise SystemExit(audit(p.parse_args()))
