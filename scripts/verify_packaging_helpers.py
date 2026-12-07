import importlib.util, sys, types, tempfile, json, hashlib, unittest, zipfile
from unittest.mock import patch
from pathlib import Path, PurePosixPath
legacy=types.ModuleType('prepare_submission_candidate')
legacy.NOTEBOOKS=('Exercise_1_MLP_Submission.ipynb','Exercise_2_CNN_Portable.ipynb','Exercise_3_Regularisation.ipynb','Exercise_4_Width_and_Depth.ipynb')
legacy.E1='20261203T191855404613Z'; legacy.E2='20261203T192959262391Z'
legacy.CAMPAIGN=Path('results/training/E3_REGULARISATION/formal_campaign'); legacy.AGGREGATED=legacy.CAMPAIGN.parent/'aggregated_training'
def require(ok,msg):
    if not ok: raise ValueError(msg)
def safe_name(name):
    p=PurePosixPath(name); require(name and not p.is_absolute() and '..' not in p.parts and '\\' not in name and ':' not in name and p.as_posix()==name,'unsafe');return p
legacy.require=require;legacy.safe_name=safe_name;legacy.add_bundle=lambda *args: None;legacy.frozen_hashes=lambda root:{'EXPERIMENT_PROTOCOL.md':'a'*64}
sys.modules[legacy.__name__]=legacy
import prepare_final_submission as m
class Checks(unittest.TestCase):
    def setUp(self): self.tmp=tempfile.TemporaryDirectory();self.root=Path(self.tmp.name).resolve()
    def tearDown(self): self.tmp.cleanup()
    def nb(self,mode):
        p=self.root/'n.ipynb';p.write_text(json.dumps({'cells':[{'cell_type':'code','source':[f'MODE = "{mode}"']},{'cell_type':'markdown','source':['hi'],'id':'dup'},{'cell_type':'code','source':['print(1)'],'id':'dup'}],'nbformat':4,'nbformat_minor':4}));return p
    def test_default(self): self.assertEqual(m.check_notebook(self.nb('reproduce_results'))['nbformat'],4)
    def test_unsafe_mode(self):
        with self.assertRaises(ValueError): m.check_notebook(self.nb('train'))
    def test_ids(self):
        nb=m.check_notebook(self.nb('reproduce_results'));src=[c['source'] for c in nb['cells']];nb=m.normalise_ids(nb);self.assertEqual(len(set(c['id'] for c in nb['cells'])),3);self.assertEqual(src,[c['source'] for c in nb['cells']]);self.assertEqual(nb['nbformat_minor'],5)
    def test_manifest(self):
        (self.root/'a').write_text('abc');p=self.root/'m.json';p.write_text(json.dumps({'a':hashlib.sha256(b'abc').hexdigest()}));self.assertEqual(m.verify_manifest(self.root,p),1);(self.root/'a').write_text('bad')
        with self.assertRaises(ValueError): m.verify_manifest(self.root,p)
    def test_traversal(self):
        with self.assertRaises(ValueError): m.safe_file(self.root,'../outside')
    def test_blocked(self):
        problems=m.inspect(self.root);self.assertTrue(any('Exercise_3' in p for p in problems));self.assertTrue(any('E3 acceptance' in p for p in problems));self.assertTrue(any('Experiment registry' in p for p in problems))
        with self.assertRaises(ValueError): m.build(self.root,self.root/'x.zip',None,None,None,'0'*40)
        self.assertFalse((self.root/'x.zip').exists())
    def test_acceptance(self):
        release=self.root/m.RELEASE;release.parent.mkdir();release.write_text('{}');self.addCleanup(setattr,m,'RELEASE_SHA',m.RELEASE_SHA);m.RELEASE_SHA=m.digest(release);decision=self.root/'docs/decision.md';decision.parent.mkdir();decision.write_text('synthetic fixture only');a=self.root/m.ACCEPTANCE;a.write_text(json.dumps({'status':'ACCEPTED_EXISTING_E3_TEST_RESULTS','approved_by':list(m.MEMBERS),'no_test_driven_changes_confirmed':True,'original_group_approval_verified':False,'repeat_evaluation_authorised':False,'release_sha256':m.digest(release),'selection_sha256':m.SELECTION_SHA,'test_zip_sha256':m.TEST_SHA,'restoration_audit_sha256':m.F1_SHA,'decision_reference':'docs/decision.md'}));self.assertEqual(m.check_acceptance(self.root,m.digest(a)),Path('docs/decision.md'))
        with self.assertRaises(ValueError): m.check_acceptance(self.root,'0'*64)
        x=json.loads(a.read_text());x['no_test_driven_changes_confirmed']=False;a.write_text(json.dumps(x))
        with self.assertRaises(ValueError): m.check_acceptance(self.root,m.digest(a))
    def test_e1_repack(self):
        payload=b'original data'; expected={'a.txt':hashlib.sha256(payload).hexdigest()};bundle=self.root/'e1.zip'
        with zipfile.ZipFile(bundle,'w') as z: z.writestr(m.E1+'/a.txt',payload)
        stage=self.root/'stage';stage.mkdir()
        with patch.object(m,'E1_BUNDLE_SHAS',{m.digest(bundle)}):
            m.add_verified_e1_bundle(bundle,stage,expected)
            self.assertEqual((stage/'checkpoints'/m.E1/'a.txt').read_bytes(),payload)
            with self.assertRaises(ValueError): m.add_verified_e1_bundle(bundle,self.root/'bad',{'a.txt':'0'*64})
        with self.assertRaises(ValueError): m.add_verified_e1_bundle(bundle,self.root/'untrusted',expected)
if __name__=='__main__': unittest.main(verbosity=2)
