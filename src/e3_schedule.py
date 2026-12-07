"""Windows-local append-only run coordinator (standard library only).

One authoritative ledger per campaign. SHA-256 anchors are supplied separately;
this is a cooperative workflow, not a distributed lock or signature service.
"""
import argparse
import hashlib
import json
import re
import shutil
import uuid
import zipfile
from contextlib import contextmanager
from pathlib import Path

FORMAL_RELEASED = True  # B5.4 readiness candidate 976f9e7 passed; formal training only.
KEYS = [(c, s) for c in ('E3-DROPOUT', 'E3-AUG') for s in (42, 123, 2026)]


def require(ok, msg):
    if not ok:
        raise ValueError(msg)


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f, 'sha256').hexdigest()


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def write(path, obj):
    with Path(path).open('x', encoding='utf-8', newline='\n') as f:
        json.dump(obj, f, sort_keys=True, indent=2); f.write('\n'); f.flush()
        import os
        os.fsync(f.fileno())


def hex_digest(value, length=64):
    return isinstance(value, str) and re.fullmatch('[0-9a-f]{'+str(length)+'}', value) is not None


def verify_permit(path, trusted, identity, condition, seed, mode):
    require(mode in ('train', 'preflight'), 'Invalid permit mode')
    require(mode != 'train' or FORMAL_RELEASED, 'Formal training locked pending B5.4')
    require(mode!='train' or identity.get('formal_training_authorised') is True, 'Source release identity mismatch')
    require(hex_digest(trusted) and sha(path)==trusted, 'Untrusted permit')
    p=read(path)
    require(p['schema']==1 and p['mode']==mode and p['source_commit']==identity['commit'] and p['manifest_sha256']==identity['manifest_sha256'], 'Permit source or mode mismatch')
    require((condition,seed) in KEYS and [condition,seed]==p['key'] and type(seed) is int, 'Permit run key mismatch')
    require(p['index']==KEYS.index((condition,seed)) and hex_digest(p['run_id'],32), 'Invalid permit identity')
    require((p['previous_ack_sha256'] is None if p['index']==0 else hex_digest(p['previous_ack_sha256'])), 'Missing predecessor acknowledgement')
    return p


@contextmanager
def lock(root):
    root.mkdir(parents=True,exist_ok=True)
    guard=root/'.lock'; guard.mkdir()  # atomic; stale lock fails closed
    try:
        yield
    finally:
        guard.rmdir()


def check_transfer(archive, receipt, trusted, permit, permit_digest):
    require(hex_digest(trusted) and sha(receipt)==trusted, 'Untrusted Windows receipt')
    r=read(receipt); c,s=permit['key']; mode=permit['mode']; rel=f'{c}/{s}/'
    require(r['schema']==1 and r['mode']==mode and [r['condition'],r['seed']]==[c,s] and r['formal_training']==(mode=='train') and r['official_test_access'] is False, 'Wrong receipt run')
    require(r['identity']['commit']==permit['source_commit'] and r['identity']['manifest_sha256']==permit['manifest_sha256'] and r.get('permit_sha256')==permit_digest, 'Wrong receipt provenance or permit')
    require(type(r['identity']['formal_training_authorised']) is bool and (mode!='train' or r['identity']['formal_training_authorised'] is True), 'Source release identity mismatch')
    expected={'configuration.json','environment.json','source_provenance.json','progress.json','epoch_metrics.csv','selected_metrics.csv','selection_manifest.json','run_summary.json','sha256_manifest.json'} | {rel+n for n in ('selected.pt','history.json','selected_metrics.json','epoch_rows.json')}
    require(set(r['files'])==expected and sha(archive)==r['archive_sha256'], 'Archive checksum or inventory mismatch')
    with zipfile.ZipFile(archive) as z:
        require(len(z.namelist())==len(expected) and set(z.namelist())==expected and z.testzip() is None,'Archive inventory or CRC mismatch')
        for info in z.infolist():
            require(not info.is_dir() and (info.external_attr>>16)&0o170000!=0o120000,'Unsafe member')
            require(hashlib.sha256(z.read(info)).hexdigest()==r['files'][info.filename], 'Member checksum mismatch')
        def j(name): return json.loads(z.read(name))
        summary, cfg, progress, sel = [j(n) for n in ('run_summary.json','configuration.json','progress.json','selection_manifest.json')]
        require(j('sha256_manifest.json')=={k:v for k,v in r['files'].items() if k!='sha256_manifest.json'}, 'Internal manifest mismatch')
        require(j('source_provenance.json')==r['identity'], 'Archived source mismatch')
        require(summary['completed'] is True and summary['official_test_access'] is False and summary['run_count']==1 and summary['epoch_rows']==(10 if mode=='train' else 2) and summary['mode']==cfg['mode']==sel['mode']==mode, 'Incomplete run')
        require(cfg['single_run']==[c,s] and cfg['permit_sha256']==summary['permit_sha256']==sel['permit_sha256']==permit_digest and summary['run_id']==sel['run_id']==permit['run_id'], 'Run permit binding mismatch')
        require(progress['active_run'] is None and progress['completed_runs']==sel['entries'] and len(sel['entries'])==1, 'Incomplete progress')
        e=sel['entries'][0]; require([e['condition'],e['seed']]==[c,s] and e['checkpoint']==rel+'selected.pt' and e['sha256']==r['files'][rel+'selected.pt'], 'Checkpoint mismatch')
        m=j(rel+'selected_metrics.json'); require(all(m[k] is None for k in ('test_accuracy','test_loss','generalisation_gap_pp')), 'Held-out metrics forbidden')
    return r


def issue(root, mode, commit, manifest, condition, seed):
    root=Path(root).resolve()
    require(mode in ('preflight','train') and (mode!='train' or FORMAL_RELEASED),'Formal training locked pending B5.4')
    require(hex_digest(commit,40) and hex_digest(manifest), 'Invalid source anchors')
    require((condition,seed) in KEYS and type(seed) is int,'Invalid run key')
    with lock(root):
        campaign=root/'campaign.json'; config=dict(mode=mode,source_commit=commit,manifest_sha256=manifest)
        if not campaign.exists(): write(campaign,config)
        require(read(campaign)==config,'Campaign identity mismatch')
        index=KEYS.index((condition,seed)); previous=None
        for i in range(len(KEYS)):
            folder=root/str(i); p=folder/'permit.json'; a=folder/'ack.json'
            if i<index:
                require(p.is_file() and a.is_file(),'Previous Windows acknowledgement required')
                ack=read(a); permit=read(p)
                require(all(permit[k]==v for k,v in config.items()) and ack['key']==list(KEYS[i]), 'Predecessor campaign mismatch')
                require(ack['permit_sha256']==sha(p) and permit['index']==i and permit['previous_ack_sha256']==previous and permit['key']==list(KEYS[i]), 'Broken acknowledgement chain')
                prior=check_transfer(folder/'run.zip',folder/'receipt.json',ack['receipt_sha256'],permit,sha(p))
                require(prior['archive_sha256']==ack['archive_sha256'],'Predecessor archive acknowledgement mismatch')
                previous=sha(a)
            else:
                require(not folder.exists(),'Run already reserved/completed or ledger out of sequence')
        folder=root/str(index); folder.mkdir()
        p=folder/'permit.json'
        write(p,dict(schema=1,**config,index=index,key=[condition,seed],run_id=uuid.uuid4().hex,previous_ack_sha256=previous))
        return p,sha(p)


def acknowledge(root, condition, seed, archive, receipt, trusted):
    root=Path(root).resolve(); require((condition,seed) in KEYS,'Invalid run key')
    with lock(root):
        folder=root/str(KEYS.index((condition,seed))); p=folder/'permit.json'; a=folder/'ack.json'
        require(p.is_file() and not a.exists(),'No outstanding reservation or already acknowledged')
        permit=read(p); campaign=read(root/'campaign.json')
        require(all(permit[k]==v for k,v in campaign.items()) and permit['key']==[condition,seed] and (permit['mode']!='train' or FORMAL_RELEASED),'Reservation mismatch or formal training locked')
        r=check_transfer(archive,receipt,trusted,permit,sha(p))
        for src,name in [(archive,'run.zip'),(receipt,'receipt.json')]:
            with Path(src).open('rb') as f,(folder/name).open('xb') as g:
                shutil.copyfileobj(f,g); g.flush(); import os; os.fsync(g.fileno())
        check_transfer(folder/'run.zip',folder/'receipt.json',trusted,permit,sha(p))
        write(a,dict(permit_sha256=sha(p),receipt_sha256=trusted,archive_sha256=r['archive_sha256'],key=permit['key']))
        return a,sha(a)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--ledger',type=Path)
    sub=p.add_subparsers(dest='action',required=True)
    i=sub.add_parser('issue'); i.add_argument('mode',choices=['train','preflight']); i.add_argument('commit'); i.add_argument('manifest'); i.add_argument('condition'); i.add_argument('seed',type=int)
    a=sub.add_parser('ack'); a.add_argument('condition'); a.add_argument('seed',type=int); a.add_argument('archive'); a.add_argument('receipt'); a.add_argument('receipt_sha256')
    args=p.parse_args()
    canonical=Path.home()/'E3_persistent'/'formal_campaign'
    if args.action=='issue':
        require(args.mode!='preflight' or (args.ledger is not None and args.ledger.resolve()!=canonical.resolve()), 'Use a separate explicit preflight ledger')
        require(args.mode!='train' or args.ledger is None or args.ledger.resolve()==canonical.resolve(), 'Use the canonical formal ledger')
    args.ledger=args.ledger or canonical
    result=issue(args.ledger,args.mode,args.commit,args.manifest,args.condition,args.seed) if args.action=='issue' else acknowledge(args.ledger,args.condition,args.seed,args.archive,args.receipt,args.receipt_sha256)
    print(result[0]); print('SHA-256:',result[1])
