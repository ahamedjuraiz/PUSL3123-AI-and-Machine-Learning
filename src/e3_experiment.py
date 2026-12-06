"""Exercise 3 training/validation runner. No official test loader is exposed here."""
import csv
import json
import sys
import tarfile
from pathlib import Path
from importlib.metadata import version

import numpy as np
import torch
from PIL import Image
from torch.utils.data import Dataset
from src.dataset import make_transforms, make_loader, prepare_cifar10, load_or_create_split
from src.evaluation import evaluate_classifier
from src.models.cnn import BaselineCNN
from src.models.regularised_cnn import DropoutCNN
from src.regularisation import build_augmentation
from src.training import fit, make_optimizer, load_checkpoint
from src.utils import load_config, seed_everything, save_json, count_trainable_parameters
from src.heldout_baseline import digest_file, digest_json
from src.e3_provenance import verify_archive, verify_extracted

CONDITIONS = ('E3-DROPOUT', 'E3-AUG')
SEEDS = (42, 123, 2026)
SPLIT_ID = '6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f'
ARCHIVE_SHA = '6d958be074577803d12ecdefd02955f39262c83c16fe9348329d7fe0b5c001ce'
MEAN = (0.4916557226, 0.4823340591, 0.4466792410)
STD = (0.2470811603, 0.2435086963, 0.2615806649)
BASELINE = 'results/training/E2_CNN/20261203T192959262391Z'


# Byte identities from reviewed B4.5 commit 97b6bfe; changes require explicit review.
FROZEN_SOURCE_HASHES = {'EXPERIMENT_PROTOCOL.md': '78a8cec004d291b18252c952cb2b35d4c8815e88da1c7d4aaf5ea0679301509f',
 'configs/baseline.yaml': '84a18f347d2917f2a225b7c0fa18ab7fa89390072ab7cfc8353acd1bf2a22f68',
 'configs/exercise3.yaml': '867fc889ad0197ee509a567cd469ca3b76330555fdfeefd4c848092232c5937c',
 'configs/splits/cifar10_split.json': '57fdef99314328a153b0ffc76c0c51e69a9215f4870c19a8e9a55b5f39dd905e',
 'results/training/E2_CNN/20261203T192959262391Z/aggregate_metrics.csv': 'd1fdcc2d8e02444d0bf6351fe7282653e86ede4fd699fdbd8a6783ecd8c54f68',
 'results/training/E2_CNN/20261203T192959262391Z/epoch_metrics.csv': 'c8ab15836c3637b3ea9b0acebbe56c64871600d022a88ec9ebfb1267babddf0a',
 'results/training/E2_CNN/20261203T192959262391Z/selected_metrics.csv': '9b7b33fecca6a50d008117b3e19aa49705a2632ba5cc74c4f18b9c42f7493b64',
 'src/dataset.py': '5bc60f45fe3b922c808e5c04687a28fa06fb64400a42ca9e11bca60add1192ef',
 'src/evaluation.py': '99d81356908a75561362a90c503ec15a68df60c706bbdd25e567ba6242d8b6a8',
 'src/models/cnn.py': 'f8c2bbe20be37dd425b214a85c50556ade09fc609de47172d9658ac648508f10',
 'src/models/regularised_cnn.py': '25633f72b3c519625d651a45f95f38467c9ed12735b8352023deddb6bd94c7e7',
 'src/regularisation.py': 'da26aa72fc71a6e2fb73361dfbc72636924452b0971777bfd37910fc707ea55c',
 'src/training.py': '5ae29e45eb7b3835d29d5117606ac663bc8863be9993ee4e77df9695750f8fda',
 'src/utils.py': '0c84b7ea641dcd579d97ce20eb6ed09ef455f5ba079d801fb27595f5176a579d'}

def require(ok, message):
    if not ok:
        raise ValueError(message)


def environment():
    return dict(python=sys.version, packages={p: version(p) for p in ('torch','torchvision','numpy','PyYAML','pytest','matplotlib')}, cuda=torch.version.cuda, gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None)


def check_formal_environment(env):
    import os, subprocess
    require(os.environ.get('CUBLAS_WORKSPACE_CONFIG')==':4096:8', 'Set deterministic CUDA workspace before process start')
    require(env['gpu']=='Tesla T4' and env['cuda']=='13.0' and all(env['packages'][p]==v for p,v in {'torch':'2.14.1+cu130','torchvision':'0.29.1+cu130','numpy':'2.4.6'}.items()), 'GPU/core package mismatch; agree deviations before training')
    check=subprocess.run([sys.executable,'-m','pip','check'],capture_output=True,text=True)
    require(check.returncode==0, 'Dependency check failed: '+check.stdout+check.stderr)
    env['pip_check_returncode']=check.returncode
    env['pip_check_output']=check.stdout+check.stderr
    env['cublas_workspace_config']=os.environ['CUBLAS_WORKSPACE_CONFIG']


def check_config(root):
    cfg = load_config(root/'configs/exercise3.yaml')
    common = load_config(root/'configs/baseline.yaml')
    require(cfg['status']=='frozen' and cfg['split_id']==SPLIT_ID and cfg['held_out_evaluation'] is False and cfg['augmentation_training_only'] is True and cfg['clean_training_evaluation'] is True, 'E3 freeze mismatch')
    expected = [dict(id='E3-BASE',reference_only=True,dropout=None,augmentation=None,expected_parameters=60362),dict(id='E3-DROPOUT',reference_only=False,dropout=dict(p=.5,location='after_flatten_before_classifier'),augmentation=None,expected_parameters=60362),dict(id='E3-AUG',reference_only=False,dropout=None,augmentation=[dict(name='RandomCrop',size=32,padding=4,padding_mode='constant',fill=0),dict(name='RandomHorizontalFlip',p=.5)],expected_parameters=60362)]
    require(cfg['conditions']==expected and cfg['baseline_training_run']=='20261203T192959262391Z', 'Condition mismatch')
    require(common['dataset']==dict(train_size=45000,validation_size=5000,split_seed=42,augmentation=False) and common['loader']==dict(batch_size=128,num_workers=0), 'Data settings mismatch')
    require(common['training']==dict(run_seeds=list(SEEDS),epochs=10,device='auto',deterministic=True,optimizer=dict(name='Adam',learning_rate=.001,weight_decay=0.)), 'Training settings mismatch')
    path=root/'configs/splits/cifar10_split.json'
    require(path.is_file(), 'Saved split required')
    split=load_or_create_split(path,50000,train_size=45000,validation_size=5000,split_seed=42)
    require(split.split_id==SPLIT_ID,'Split mismatch')
    return cfg,common


def extract_training(archive, destination):
    """Copy only the six approved regular files, never extract test_batch."""
    require(digest_file(archive)==ARCHIVE_SHA,'Official archive SHA-256 mismatch')
    names={f'cifar-10-batches-py/data_batch_{i}' for i in range(1,6)}|{'cifar-10-batches-py/batches.meta'}
    destination.mkdir(parents=True,exist_ok=False)
    with tarfile.open(archive,'r:gz') as tar:
        members=[m for m in tar if m.name in names]
        require(len(members)==len(names) and {m.name for m in members}==names and all(m.isfile() for m in members),'Invalid training archive inventory')
        for m in members:
            target=destination/m.name
            target.parent.mkdir(exist_ok=True)
            with tar.extractfile(m) as stream, target.open('xb') as out:
                import shutil
                shutil.copyfileobj(stream,out)
    require(not list(destination.rglob('test_batch')),'Unexpected test data')


class SyntheticImages(Dataset):
    def __init__(self, indices, transform):
        self.indices=list(indices)
        self.transform=transform
    def __len__(self):
        return len(self.indices)
    def __getitem__(self, index):
        i=self.indices[index]
        pixels=np.random.default_rng(i).integers(0,256,(32,32,3),dtype=np.uint8)
        return self.transform(Image.fromarray(pixels)), i%10


def synthetic_views(condition):
    train, clean=make_transforms((.5,)*3,(.25,)*3,augmentation=build_augmentation(condition))
    return SyntheticImages(range(24),train),SyntheticImages(range(24,36),clean),SyntheticImages(range(24),clean)


def write_csv(path, rows):
    with path.open('x', newline='', encoding='utf-8') as stream:
        writer=csv.DictWriter(stream,fieldnames=list(rows[0]));writer.writeheader();writer.writerows(rows)


def run_one(condition, seed, views, device, epochs, batch_size, folder, metadata):
    require(condition in CONDITIONS, 'Unknown trainable E3 condition')
    folder.mkdir(parents=True,exist_ok=False)
    seed_everything(seed)
    factory=DropoutCNN if condition=='E3-DROPOUT' else BaselineCNN
    model=factory().to(device)
    require(count_trainable_parameters(model)==60362,'Parameter count mismatch')
    train,val,clean=views
    options=dict(batch_size=batch_size,num_workers=0,seed=seed,pin_memory=False)
    train_loader=make_loader(train,shuffle=True,**options)
    val_loader=make_loader(val,shuffle=False,**options)
    clean_loader=make_loader(clean,shuffle=False,**options)
    optimizer=make_optimizer(model,name='Adam',learning_rate=.001,weight_decay=0.)
    ckpt=folder/'selected.pt'
    result=fit(model,train_loader,val_loader,optimizer,device,epochs=epochs,checkpoint_path=ckpt,history_path=folder/'history.json',metadata=metadata)
    best=max(result.history,key=lambda row:row.validation.accuracy)
    require(result.selected_epoch==best.epoch,'Wrong selected epoch')
    restored=factory().to(device)
    record=load_checkpoint(ckpt,restored,map_location=device)
    require(record['epoch']==best.epoch and record['metadata']==metadata,'Checkpoint metadata mismatch')
    validation=evaluate_classifier(restored,val_loader,device)
    training=evaluate_classifier(restored,clean_loader,device)
    require(validation.samples==len(val) and training.samples==len(clean),'Wrong sample count')
    require(validation.accuracy==best.validation.accuracy and np.isclose(validation.loss,best.validation.loss,rtol=1e-6,atol=1e-7),'Restoration mismatch')
    rows=[dict(condition=condition,seed=seed,epoch=r.epoch,training_loss=r.train.loss,validation_loss=r.validation.loss,training_accuracy_pct=100*r.train.accuracy,validation_accuracy_pct=100*r.validation.accuracy) for r in result.history]
    selected=dict(condition=condition,seed=seed,selected_epoch=best.epoch,train_loss=best.train.loss,validation_loss=validation.loss,validation_accuracy=100*validation.accuracy,clean_train_loss=training.loss,clean_train_accuracy=100*training.accuracy,test_accuracy=None,test_loss=None,generalisation_gap_pp=None,trainable_parameters=result.trainable_parameters,training_seconds=result.training_seconds,checkpoint_sha256=digest_file(ckpt))
    save_json(folder/'selected_metrics.json',selected)
    return rows,selected


def manifest(folder):
    return {p.relative_to(folder).as_posix():digest_file(p) for p in sorted(folder.rglob('*')) if p.is_file() and p.name!='sha256_manifest.json'}


def verify_run_source(root, *, source_archive, provenance_manifest, trusted_manifest_digest, source_commit):
    """Verify an isolated extracted commit; trust anchors must be independently reviewed.

    Use a fresh process with bytecode writes disabled (-B). This verifies files
    and module origins, not a hostile interpreter or in-memory monkeypatches.
    """
    root = Path(root).resolve()
    require(all(x is not None for x in (source_archive, provenance_manifest, trusted_manifest_digest, source_commit)),
            'Independent provenance inputs required')
    record = verify_archive(source_archive, provenance_manifest, trusted_manifest_digest, source_commit)
    verify_extracted(root, record)
    from src import e3_schedule as schedule
    for name, module in list(sys.modules.items()):
        if name == 'src' or name.startswith('src.'):
            origin = getattr(module, '__file__', None)
            require(origin is not None, 'Unverifiable source module origin: '+name)
            path = Path(origin).resolve()
            require(path.is_relative_to(root), 'Foreign source module: '+name)
            require(path.relative_to(root).as_posix() in record['files'], 'Unmanifested source module: '+name)
    require(all(record['files'].get(p)==h for p,h in FROZEN_SOURCE_HASHES.items()), 'Frozen source bytes mismatch')
    check_config(root)
    return dict(commit=record['commit'], tree=record['tree'], archive_sha256=record['archive_sha256'],
                manifest_sha256=trusted_manifest_digest, files_verified=len(record['files']),
                frozen_files_verified=len(FROZEN_SOURCE_HASHES), formal_training_authorised=schedule.FORMAL_RELEASED)


def execute(root, output, *, mode='preflight', archive=None, source_commit=None,
            source_archive=None, provenance_manifest=None, trusted_manifest_digest=None,
            single_run=None, permit_path=None, trusted_permit_digest=None):
    root,output=Path(root).resolve(),Path(output).resolve()
    require(mode in ('preflight','train','provenance'),'Unsupported mode; held-out evaluation is locked in this revision')
    # Formal execution remains locked until an explicitly reviewed B5.4 release.
    # A notebook Boolean or a syntactically valid SHA is not provenance.
    from src import e3_schedule as schedule
    require(mode != 'train' or schedule.FORMAL_RELEASED, 'Formal training locked pending B5.4')
    require(mode != 'train' or single_run is not None, 'Formal single-run selection required')
    require(mode != 'train' or (permit_path is not None and trusted_permit_digest is not None), 'Windows permit required')
    require((permit_path is None)==(trusted_permit_digest is None), 'Incomplete permit inputs')
    require(permit_path is None or (single_run is not None and mode in ('train','preflight')), 'Permit requires isolated run')
    if single_run is not None:
        require(mode in ("preflight","train") and isinstance(single_run, tuple) and len(single_run)==2
                and single_run[0] in CONDITIONS and type(single_run[1]) is int
                and single_run[1] in SEEDS, "Invalid single-run selection")
        require(all(x is not None for x in (source_archive, provenance_manifest, trusted_manifest_digest, source_commit)),
                "Single-run provenance required")
    provenance = None
    if mode in ('train','provenance') or any(x is not None for x in (source_archive, provenance_manifest, trusted_manifest_digest)):
        require(not output.is_relative_to(root), 'Provenance output must be outside source tree')
        provenance = verify_run_source(root, source_archive=source_archive, provenance_manifest=provenance_manifest,
                                       trusted_manifest_digest=trusted_manifest_digest, source_commit=source_commit)
    if permit_path is not None:
        permit=schedule.verify_permit(permit_path,trusted_permit_digest,provenance,*single_run,mode)
        require(output.name==permit['run_id'], 'Output must use reserved run ID')
    if mode == 'provenance':
        output.mkdir(parents=True, exist_ok=False)
        save_json(output/'source_provenance.json', provenance)
        save_json(output/'run_summary.json', dict(mode=mode, completed=True, formal_training=False, official_test_access=False))
        save_json(output/'sha256_manifest.json', manifest(output))
        return output
    cfg,common=check_config(root)
    env=environment()
    if mode=='train':
        check_formal_environment(env)
        require(source_commit and len(source_commit)==40 and all(c in '0123456789abcdef' for c in source_commit),'Committed source SHA required')
        require(archive is not None,'Verified official archive required')
    output.mkdir(parents=True,exist_ok=False)
    run_id=output.name
    device=torch.device('cuda' if mode=='train' else 'cpu')
    source_paths=[p for base in ('src','configs','tests') for p in (root/base).rglob('*') if p.is_file() and p.suffix in ('.py','.json','.yaml')]
    source_paths += [root/'experiment_results.csv', root/'notebooks/Exercise_3_Regularisation.ipynb']
    sources={p.relative_to(root).as_posix():digest_file(p) for p in sorted(source_paths)}
    configuration = dict(mode=mode,e3=cfg,common=common,source_commit=source_commit,source_hashes=sources)
    if single_run is not None:
        configuration["single_run"] = list(single_run)
    if permit_path is not None:
        configuration['permit_sha256']=trusted_permit_digest
    if provenance is not None:
        configuration['source_provenance_sha256'] = digest_json(provenance)
        save_json(output/'source_provenance.json', provenance)
    save_json(output/'configuration.json',configuration)
    save_json(output/'environment.json',env)
    all_rows=[]; selected=[]; entries=[]
    active=None
    save_json(output/'progress.json', dict(completed_runs=[], active_run=None))
    try:
        if mode=='train':
            data_root=output.parent/(run_id+'_training_data')
            extract_training(Path(archive),data_root)
        for condition in ((single_run[0],) if single_run is not None else CONDITIONS):
            if mode=='train':
                data=prepare_cifar10(data_root,root/'configs/splits/cifar10_split.json',download=False,augmentation=build_augmentation(condition))
                require(data.split.split_id==SPLIT_ID and np.allclose(data.mean,MEAN,rtol=0,atol=1e-9) and np.allclose(data.std,STD,rtol=0,atol=1e-9),'Preprocessing mismatch')
                views=(data.train,data.validation,data.clean_train)
                require(tuple(map(len,views))==(45000,5000,45000), 'Formal split sizes mismatch')
                prep=dict(mean=data.mean,std=data.std,split_id=data.split.split_id)
            else:
                views=synthetic_views(condition)
                prep=dict(mean=(.5,)*3,std=(.25,)*3,split_id='synthetic-only')
            for seed in ((single_run[1],) if single_run is not None else (SEEDS if mode=='train' else (42,))):
                relative=Path(condition)/str(seed)
                active=dict(condition=condition,seed=seed)
                save_json(output/'progress.json',dict(completed_runs=entries,active_run=active))
                metadata=dict(mode=mode,condition=condition,seed=seed,run_id=run_id,source_commit=source_commit,preprocessing=prep)
                if permit_path is not None:
                    metadata['permit_sha256']=trusted_permit_digest
                if provenance is not None:
                    metadata['source_provenance'] = provenance
                # JSON-compatible metadata keeps strict restore comparisons stable.
                metadata=json.loads(json.dumps(metadata))
                rows,metrics=run_one(condition,seed,views,device,10 if mode=='train' else 2,128 if mode=='train' else 8,output/relative,metadata)
                all_rows.extend(rows);selected.append(metrics)
                entries.append(dict(condition=condition,seed=seed,selected_epoch=metrics['selected_epoch'],checkpoint=(relative/'selected.pt').as_posix(),sha256=metrics['checkpoint_sha256']))
                # Persist completed runs before starting another condition.
                save_json(output/relative/'epoch_rows.json',rows)
                active=None
                save_json(output/'progress.json',dict(completed_runs=entries,active_run=None))
                print(condition,seed,'selected epoch',metrics['selected_epoch'],flush=True)
        require(all(digest_file(root/p)==h for p,h in sources.items()),'Source changed during run')
        if provenance is not None:
            require(verify_run_source(root, source_archive=source_archive, provenance_manifest=provenance_manifest,
                                      trusted_manifest_digest=trusted_manifest_digest, source_commit=source_commit)==provenance,
                    'Source provenance changed during run')
        write_csv(output/'epoch_metrics.csv',all_rows)
        write_csv(output/'selected_metrics.csv',selected)
        selection=dict(run_id=run_id,mode=mode,entries=entries)
        if permit_path is not None:
            selection['permit_sha256']=trusted_permit_digest
        if provenance is not None:
            selection['source_provenance_sha256'] = digest_json(provenance)
        save_json(output/'selection_manifest.json',selection)
        summary = dict(run_id=run_id,mode=mode,completed=True,run_count=len(selected),epoch_rows=len(all_rows),selection_sha256=digest_json(selection),official_test_access=False)
        if permit_path is not None:
            summary['permit_sha256']=trusted_permit_digest
        if provenance is not None:
            summary['source_provenance_sha256'] = digest_json(provenance)
        save_json(output/'run_summary.json',summary)
    except (Exception, KeyboardInterrupt) as error:
        save_json(output/'failure.json',dict(type=type(error).__name__,message=str(error),active_run=active,completed_runs=len(entries)))
        raise
    finally:
        save_json(output/'sha256_manifest.json',manifest(output))
    return output


def reproduce(root, folder):
    """Development-only comparison. Never treat synthetic metrics as formal results."""
    import pandas as pd
    import matplotlib.pyplot as plt
    root,folder=Path(root),Path(folder)
    expected=json.loads((folder/'sha256_manifest.json').read_text())
    require(expected==manifest(folder),'Evidence inventory or checksum mismatch')
    summary=json.loads((folder/'run_summary.json').read_text())
    require(summary['mode']=='train' and summary['completed'] and summary['run_count']==6,'Formal evidence required')
    selected=pd.read_csv(folder/'selected_metrics.csv')
    require(set(zip(selected.condition,selected.seed))=={(c,s) for c in CONDITIONS for s in SEEDS} and len(selected)==6,'Wrong run inventory')
    baseline=pd.read_csv(root/BASELINE/'selected_metrics.csv').assign(condition='E3-BASE')
    combined=pd.concat([baseline,selected],ignore_index=True)
    cols=['validation_accuracy','clean_train_accuracy','train_loss','validation_loss','trainable_parameters']
    print(combined.groupby('condition')[cols].agg(['mean','std']).to_string())
    epochs=pd.concat([pd.read_csv(root/BASELINE/'epoch_metrics.csv').assign(condition='E3-BASE'),pd.read_csv(folder/'epoch_metrics.csv')])
    for metric in ('training_loss','validation_loss','validation_accuracy_pct'):
        fig,ax=plt.subplots();epochs.groupby(['epoch','condition'])[metric].mean().unstack().plot(ax=ax);ax.set_ylabel(metric);ax.set_title('Development results: mean across three seeds');plt.show()
    return combined
