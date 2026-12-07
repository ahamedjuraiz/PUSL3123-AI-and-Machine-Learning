import json
import subprocess
import zipfile
import pytest
from src.e3_provenance import export_committed, verify_archive, verify_extracted, sha

@pytest.fixture
def exported(tmp_path):
    root=tmp_path/'repo';root.mkdir()
    def git(*args): subprocess.check_call(['git','-C',str(root),*args],stdout=subprocess.DEVNULL)
    git('init');git('config','user.name','Fixture');git('config','user.email','fixture@example.invalid')
    (root/'source.py').write_bytes(b'print(1)\n');git('add','.');git('commit','-m','fixture')
    archive=tmp_path/'source.zip'; manifest=tmp_path/'manifest.json'
    digest=export_committed(root,archive,manifest)
    record=json.loads(manifest.read_text())
    return root,archive,manifest,digest,record


def test_export_and_verify(exported,tmp_path):
    _,a,m,h,r=exported
    assert verify_archive(a,m,h,r['commit'])==r
    dest=tmp_path/'extracted'
    with zipfile.ZipFile(a) as z:z.extractall(dest)
    verify_extracted(dest,r)

@pytest.mark.parametrize('kind',['modified','extra','missing'])
def test_extracted_tampering(exported,tmp_path,kind):
    _,a,m,h,r=exported;dest=tmp_path/'extracted'
    with zipfile.ZipFile(a) as z:z.extractall(dest)
    p=dest/'source.py'
    if kind=='modified':p.write_bytes(b'changed')
    elif kind=='extra':(dest/'extra.py').write_bytes(b'')
    else:p.unlink()
    with pytest.raises(ValueError,match='inventory'):verify_extracted(dest,r)

@pytest.mark.parametrize('kind',['digest','commit','archive'])
def test_provenance_rejection(exported,kind):
    _,a,m,h,r=exported
    commit=r['commit']
    if kind=='digest':h='0'*64
    elif kind=='commit':commit='0'*40
    else:
        with zipfile.ZipFile(a,'a') as z:z.writestr('extra.py','')
    with pytest.raises(ValueError):verify_archive(a,m,h,commit)


def test_dirty_export(exported,tmp_path):
    root,*_=exported;(root/'source.py').write_bytes(b'changed')
    with pytest.raises(ValueError,match='Dirty'):export_committed(root,tmp_path/'new.zip',tmp_path/'new.json')
