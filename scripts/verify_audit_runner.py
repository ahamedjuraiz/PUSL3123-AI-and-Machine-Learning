"""Offline checks of the audit runner; not a substitute for candidate execution.

Pass the retained V4 evidence and the original E2 archive as arguments.
"""
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import zipfile

import audit_final_submission as a


def rejects(fn):
    try: fn()
    except (RuntimeError, ValueError, KeyError, OSError): return
    raise AssertionError('Expected rejection')


def main(v4, e2_bundle):
    results=[]
    def check(name, fn):
        fn(); results.append(name); print(name, 'PASS', flush=True)
    with tempfile.TemporaryDirectory() as td:
        p=Path(td)
        def archive_fixture():
            zpath=p/'candidate.zip'; content=b'fixture only'; m={'README.md':a.sha(content)}
            with zipfile.ZipFile(zpath,'w') as z:
                z.writestr(a.ROOT_NAME+'/README.md',content); z.writestr(a.ROOT_NAME+'/sha256_manifest.json',json.dumps(m))
            root=a.unpack(zpath,p/'extracted',a.digest(zpath)); assert a.verify_manifest(root)==1
            rejects(lambda:a.unpack(zpath,p/'wrong','0'*64))
            (root/'README.md').write_bytes(b'tampered'); rejects(lambda:a.verify_manifest(root))
        check('Safe extraction, wrong archive hash and modified file rejection',archive_fixture)
        def traversal_fixture():
            zpath=p/'bad.zip'
            with zipfile.ZipFile(zpath,'w') as z: z.writestr(a.ROOT_NAME+'/../escape',b'x')
            rejects(lambda:a.unpack(zpath,p/'bad_extract',a.digest(zpath)))
            assert not (p/'bad_extract').exists()
        check('Unsafe ZIP traversal rejection',traversal_fixture)
        def nested_fixture():
            root=p/'nested'; (root/'synthetic').mkdir(parents=True); (root/'synthetic/x').write_text('x')
            a.write(root/'synthetic/sha256_manifest.json',{'x':a.digest(root/'synthetic/x')})
            a.write(root/'sha256_manifest.json',{'synthetic/x':a.digest(root/'synthetic/x')})
            assert a.verify_manifest(root,nested=True)==1 and a.verify_manifest(root/'synthetic',nested=True)==1
            (root/'synthetic/x').write_text('bad'); rejects(lambda:a.verify_manifest(root,nested=True))
        check('E3-style nested manifests and tamper rejection',nested_fixture)
        def mode_fixture():
            nb={'cells':[{'cell_type':'markdown','source':['# title\n']},{'cell_type':'code','source':['MODE = "reproduce_results"\n','OUTPUT_PARENT = None\n','CONFIRM_TRAIN = False\n'], 'outputs':[], 'execution_count':3},{'cell_type':'code','source':['print(1)\n'],'outputs':[], 'execution_count':4}]}
            n=a.configure(nb,'preflight',p/'out'); assert n['cells'][1]['source'].startswith('MODE = "preflight"'); assert 'OUTPUT_PARENT = ' + repr(str(p/'out')) in n['cells'][1]['source']; assert n['cells'][2]['source']=='print(1)\n'; assert n['cells'][2]['execution_count'] is None
            rejects(lambda:a.configure({'cells':[{'cell_type':'code','source':'MODE = "reproduce_results"\nCONFIRM_TRAIN = True'}]},'preflight',None))
            rejects(lambda:a.configure({'cells':[{'cell_type':'code','source':'MODE = "reproduce_results"'}]},'train',None))
        check('Safe mode configuration, source-array normalisation and guard checks',mode_fixture)
        def numerical_fixture():
            x=[{'seed':'42','test_accuracy':'71.48'}]; y=[{'seed':'42','test_accuracy':'71.48000000001'}]; assert a.compare_rows(x,y,('seed',),('test_accuracy',))==1
            rejects(lambda:a.compare_rows(x,[{'seed':'42','test_accuracy':'72.0'}],('seed',),('test_accuracy',)))
            rejects(lambda:a.compare_rows(x,x+x,('seed',),('test_accuracy',)))
        check('Numerical parity, tamper and duplicate-row rejection',numerical_fixture)
        def prior_evidence():
            root=p/'v4'; root.mkdir()
            with zipfile.ZipFile(v4) as z: assert z.testzip() is None; z.extractall(root)
            records=json.loads((root/'audit_results.json').read_text())['results']; assert len(records)==6
            count=0
            for record in records:
                ex,mode=record['exercise'],record['mode']; case=root/(ex+'_'+mode); runs=list((case/a.NOTEBOOKS[ex][-1]).iterdir()); assert len(runs)==1
                run=runs[0]; count+=a.verify_manifest(run); a.verify_status(ex,mode,run)
            assert count==139
        check('Retained V4 actual output evidence: six statuses, 139 hashes',prior_evidence)
        def original_e2():
            assert a.digest(e2_bundle)==a.E2_BUNDLE
            root=p/'e2'; root.mkdir()
            with zipfile.ZipFile(e2_bundle) as z: assert z.testzip() is None; z.extractall(root)
            root=root/a.E2_RUN; m=root/'artifact_manifest.json'; assert a.digest(m)==a.E2_MEMBER_MANIFEST
            assert a.check_members(root,a.read(m),('artifact_manifest.json',))==25
        check('Actual original E2 ZIP and 25 member hashes',original_e2)
        def kernel_smoke():
            # Deliberately poisoned inherited profile; isolated launcher must ignore it.
            old=p/'poisoned'; (old/'profile_default').mkdir(parents=True)
            (old/'profile_default/ipython_kernel_config.py').write_text("c = get_config()\nc.IPKernelApp.kernel_class = 'google.colab._kernel.Kernel'\nc.IPKernelApp.extensions = ['google.colab.fake']\n")
            os.environ['IPYTHONDIR']=str(old)
            env=a.isolated_environment(p/'kernel',Path(sys.executable).resolve())
            code="import nbformat; from nbclient import NotebookClient; nb=nbformat.v4.new_notebook(cells=[nbformat.v4.new_code_cell('import torch, torchvision\\nassert not torch.cuda.is_available()\\nprint(\\\"KERNEL PASS\\\")')]); NotebookClient(nb,timeout=60,startup_timeout=60,kernel_name='pusl3123-isolated').execute(); print(nb.cells[0].outputs[0].text)"
            proc=subprocess.run([sys.executable,'-B','-c',code],env=env,capture_output=True,text=True,timeout=90)
            assert proc.returncode==0 and 'KERNEL PASS' in proc.stdout,proc.stdout+proc.stderr
        check('Standard isolated IPython kernel smoke (poisoned profile)',kernel_smoke)
    print(json.dumps({'passed':len(results),'checks':results,'scope':'runner fixtures + prior real evidence + kernel smoke; final extracted candidate NOT CHECKED'},indent=2))

if __name__=='__main__': main(Path(sys.argv[1]),Path(sys.argv[2]))
