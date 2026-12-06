"""Export/recover a completed provenance-bound run; no held-out evaluation."""
import csv
import json
import math
import zipfile
from pathlib import Path
import torch
from src.e3_experiment import CONDITIONS, SEEDS, SPLIT_ID, MEAN, STD, require, digest_file, digest_json
from src.models.cnn import BaselineCNN
from src.models.regularised_cnn import DropoutCNN
from src.training import load_checkpoint
from src.utils import count_trainable_parameters


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8'))


def inventory(root):
    paths = list(Path(root).rglob('*'))
    require(not any(p.is_symlink() for p in paths), 'Symlink rejected')
    return {p.relative_to(root).as_posix(): digest_file(p) for p in paths if p.is_file()}


def validate(root, expected_identity, condition, seed, *, mode="preflight", permit_sha256=None):
    require(mode in ("preflight","train") and (mode!="train" or permit_sha256 is not None), "Invalid export mode or missing permit")
    epochs=10 if mode=="train" else 2
    root = Path(root)
    require(condition in CONDITIONS and type(seed) is int and seed in SEEDS, 'Invalid run key')
    rel = f'{condition}/{seed}/'
    names = {'configuration.json','environment.json','source_provenance.json','progress.json',
             'epoch_metrics.csv','selected_metrics.csv','selection_manifest.json','run_summary.json',
             'sha256_manifest.json'} | {rel+n for n in ('selected.pt','history.json','selected_metrics.json','epoch_rows.json')}
    observed = inventory(root)
    require(set(observed)==names, 'Incomplete or unexpected run inventory')
    require(read(root/'sha256_manifest.json')=={k:v for k,v in observed.items() if k!='sha256_manifest.json'}, 'Run manifest mismatch')
    identity = read(root/'source_provenance.json')
    require(identity==expected_identity and type(identity['formal_training_authorised']) is bool and (mode!='train' or identity['formal_training_authorised'] is True), 'Source identity mismatch')
    binding = digest_json(identity)
    cfg, sel, summary, progress = [read(root/n) for n in ('configuration.json','selection_manifest.json','run_summary.json','progress.json')]
    require(all(x['source_provenance_sha256']==binding for x in (cfg,sel,summary)), 'Provenance binding mismatch')
    require(cfg['mode']==sel['mode']==summary['mode']==mode and cfg['single_run']==[condition,seed] and cfg['source_commit']==identity['commit'], 'Wrong run mode/key')
    require(summary['completed'] is True and summary['official_test_access'] is False and summary['run_count']==1 and summary['epoch_rows']==epochs and summary['selection_sha256']==digest_json(sel), 'Incomplete run summary')
    require(progress['active_run'] is None and progress['completed_runs']==sel['entries'] and len(sel['entries'])==1, 'Incomplete progress')
    entry=sel['entries'][0]
    require(entry['condition']==condition and entry['seed']==seed and entry['checkpoint']==rel+'selected.pt' and entry['sha256']==observed[rel+'selected.pt'], 'Wrong checkpoint identity')
    metrics=read(root/(rel+'selected_metrics.json')); rows=read(root/(rel+'epoch_rows.json')); history=read(root/(rel+'history.json'))
    require(metrics['condition']==condition and metrics['seed']==seed and metrics['checkpoint_sha256']==entry['sha256'] and metrics['trainable_parameters']==60362, 'Wrong selected metrics')
    require(all(metrics[k] is None for k in ('test_accuracy','test_loss','generalisation_gap_pp')), 'Held-out metrics forbidden')
    require(len(rows)==len(history['history'])==epochs and [r['epoch'] for r in rows]==list(range(1,epochs+1)), 'Incomplete epoch history')
    for r,h in zip(rows,history['history']):
        require(r['condition']==condition and r['seed']==seed and r['epoch']==h['epoch'], 'Epoch key mismatch')
        for prefix, key in [('training','train'),('validation','validation')]:
            require(h[key]['samples']==({'train':45000,'validation':5000} if mode=='train' else {'train':24,'validation':12})[key], 'Wrong epoch sample count')
            require(math.isfinite(r[prefix+'_loss']) and r[prefix+'_loss']==h[key]['loss'] and r[prefix+'_accuracy_pct']==100*h[key]['accuracy'] and 0<=h[key]['accuracy']<=1, 'Epoch metric mismatch')
    for name, expected in [("epoch_metrics.csv",rows),("selected_metrics.csv",[metrics])]:
        with (root/name).open(newline="",encoding="utf-8") as f:
            actual=list(csv.DictReader(f))
        require(actual==[{k: "" if v is None else str(v) for k,v in row.items()} for row in expected], "CSV metric mismatch")
    require(all(math.isfinite(metrics[k]) for k in ("clean_train_loss","clean_train_accuracy","train_loss","validation_loss","training_seconds")) and 0<=metrics["clean_train_accuracy"]<=100, "Invalid selected metrics")
    best=max(rows,key=lambda r:r['validation_accuracy_pct'])
    require(best['epoch']==metrics['selected_epoch']==entry['selected_epoch']==history['selected_epoch'] and metrics['validation_accuracy']==best['validation_accuracy_pct'], 'Wrong selected epoch')
    model=DropoutCNN() if condition=='E3-DROPOUT' else BaselineCNN()
    restored=load_checkpoint(root/(rel+'selected.pt'),model,map_location='cpu')
    meta=restored['metadata']
    require(meta==history['metadata'] and meta['source_provenance']==identity and meta['condition']==condition and meta['seed']==seed and meta['mode']==mode and meta['run_id']==summary['run_id']==sel['run_id'] and meta['preprocessing']['split_id']==(SPLIT_ID if mode=='train' else 'synthetic-only'), 'Checkpoint metadata mismatch')
    require(all(x.get('permit_sha256')==permit_sha256 for x in (cfg,sel,summary,meta)), 'Permit binding mismatch')
    if mode=='train':
        import numpy as np
        require(np.allclose(meta['preprocessing']['mean'],MEAN,rtol=0,atol=1e-9) and np.allclose(meta['preprocessing']['std'],STD,rtol=0,atol=1e-9),'Wrong formal preprocessing')
    require(math.isclose(metrics['validation_loss'],best['validation_loss'],rel_tol=1e-6,abs_tol=1e-7) and metrics['train_loss']==best['training_loss'],'Selected loss mismatch')
    require(restored['epoch']==best['epoch'] and restored['validation']['samples']==(5000 if mode=='train' else 12) and restored['validation']['loss']==best['validation_loss'] and 100*restored['validation']['accuracy']==best['validation_accuracy_pct'] and count_trainable_parameters(model)==60362 and all(torch.isfinite(p).all().item() for p in model.parameters()), 'Checkpoint restoration mismatch')
    return observed


def export_run(root, destination, expected_identity, condition, seed, *, mode="preflight", permit_sha256=None):
    root, destination=Path(root).resolve(),Path(destination).resolve()
    require(not destination.is_relative_to(root), 'Export inside run rejected')
    observed=validate(root,expected_identity,condition,seed,mode=mode,permit_sha256=permit_sha256)
    destination.mkdir(parents=True,exist_ok=False)
    archive=destination/'run.zip'; receipt=destination/'receipt.json'
    with zipfile.ZipFile(archive,'x',compression=zipfile.ZIP_DEFLATED) as z:
        for name in sorted(observed): z.write(root/name,name)
    record=dict(schema=1,mode=mode,condition=condition,seed=seed,identity=expected_identity,
                files=observed,archive_sha256=digest_file(archive),formal_training=(mode=='train'),official_test_access=False)
    if permit_sha256 is not None: record['permit_sha256']=permit_sha256
    # Receipt is published only after independently reading back the archive.
    check_zip(archive,record)
    require(inventory(root)==observed,'Run changed during export')
    with receipt.open('x',encoding='utf-8',newline='\n') as f: json.dump(record,f,indent=2,sort_keys=True); f.write('\n')
    return archive,receipt,digest_file(receipt)


def check_zip(archive, record):
    import hashlib
    require(digest_file(archive)==record['archive_sha256'],'Archive checksum mismatch')
    with zipfile.ZipFile(archive) as z:
        names=z.namelist()
        require(len(names)==len(set(names)) and set(names)==set(record['files']), 'Archive inventory mismatch')
        require(z.testzip() is None,'Archive CRC mismatch')
        for info in z.infolist():
            p=Path(info.filename)
            require(not p.is_absolute() and '..' not in p.parts and '\\' not in info.filename and ':' not in info.filename and p.as_posix()==info.filename and not info.is_dir() and (info.external_attr>>16)&0o170000!=0o120000,'Unsafe archive path')
            require(hashlib.sha256(z.read(info)).hexdigest()==record['files'][info.filename],'Archive member mismatch')


def recover_run(archive, receipt, trusted_receipt_sha256, destination, expected_identity, condition, seed, *, mode="preflight", permit_sha256=None):
    require(digest_file(receipt)==trusted_receipt_sha256,'Untrusted receipt')
    record=read(receipt)
    require(record['schema']==1 and record['mode']==mode and record['condition']==condition and record['seed']==seed and record['identity']==expected_identity and record['formal_training']==(mode=='train') and record.get('permit_sha256')==permit_sha256 and record['official_test_access'] is False,'Receipt identity mismatch')
    rel=f'{condition}/{seed}/'
    expected_names={'configuration.json','environment.json','source_provenance.json','progress.json','epoch_metrics.csv','selected_metrics.csv','selection_manifest.json','run_summary.json','sha256_manifest.json'} | {rel+n for n in ('selected.pt','history.json','selected_metrics.json','epoch_rows.json')}
    require(set(record['files'])==expected_names,'Receipt inventory mismatch')
    check_zip(archive,record)
    destination=Path(destination); destination.mkdir(parents=True,exist_ok=False)
    with zipfile.ZipFile(archive) as z:
        for name in z.namelist():
            target=destination/name; target.parent.mkdir(parents=True,exist_ok=True)
            with target.open('xb') as f: f.write(z.read(name))
    require(validate(destination,expected_identity,condition,seed,mode=mode,permit_sha256=permit_sha256)==record['files'],'Recovered bytes mismatch')
    return destination
