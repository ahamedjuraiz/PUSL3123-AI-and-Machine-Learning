"""Exercise 3 development runner. No official test loader is exposed here."""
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

CONDITIONS = ('E3-DROPOUT', 'E3-AUG')
SEEDS = (42, 123, 2026)
SPLIT_ID = '6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f'
ARCHIVE_SHA = '6d958be074577803d12ecdefd02955f39262c83c16fe9348329d7fe0b5c001ce'
MEAN = (0.4916557226, 0.4823340591, 0.4466792410)
STD = (0.2470811603, 0.2435086963, 0.2615806649)
BASELINE = 'results/training/E2_CNN/20261203T192959262391Z'


def require(ok, message):
    if not ok:
        raise ValueError(message)


def environment():
    return dict(python=sys.version, packages={p: version(p) for p in ('torch','torchvision','numpy','PyYAML','pytest','matplotlib')}, cuda=torch.version.cuda, gpu=torch.cuda.get_device_name(0) if torch.cuda.is_available() else None)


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


def execute(root, output, *, mode='preflight', archive=None, source_commit=None):
    root,output=Path(root).resolve(),Path(output).resolve()
    require(mode in ('preflight','train'),'Unsupported mode; held-out evaluation is locked in this revision')
    # B1 deliberately disables formal execution at the runner boundary.
    # A notebook Boolean or a syntactically valid SHA is not provenance.
    require(mode != 'train', 'Formal training locked pending Stage B acceptance and provenance verification')
    cfg,common=check_config(root)
    env=environment()
    if mode=='train':
        require(source_commit and len(source_commit)==40 and all(c in '0123456789abcdef' for c in source_commit),'Committed source SHA required')
        require(archive is not None,'Verified official archive required')
        require(env['gpu']=='Tesla T4' and env['cuda']=='13.0' and all(env['packages'][p]==v for p,v in {'torch':'2.14.1+cu130','torchvision':'0.29.1+cu130','numpy':'2.4.6'}.items()),'GPU/core package mismatch; agree deviations before training')
    output.mkdir(parents=True,exist_ok=False)
    run_id=output.name
    device=torch.device('cuda' if mode=='train' else 'cpu')
    source_paths=[p for base in ('src','configs','tests') for p in (root/base).rglob('*') if p.is_file() and p.suffix in ('.py','.json','.yaml')]
    source_paths += [root/'experiment_results.csv', root/'notebooks/Exercise_3_Regularisation.ipynb']
    sources={p.relative_to(root).as_posix():digest_file(p) for p in sorted(source_paths)}
    save_json(output/'configuration.json',dict(mode=mode,e3=cfg,common=common,source_commit=source_commit,source_hashes=sources))
    save_json(output/'environment.json',env)
    all_rows=[]; selected=[]; entries=[]
    active=None
    save_json(output/'progress.json', dict(completed_runs=[], active_run=None))
    try:
        if mode=='train':
            data_root=output.parent/(run_id+'_training_data')
            extract_training(Path(archive),data_root)
        for condition in CONDITIONS:
            if mode=='train':
                data=prepare_cifar10(data_root,root/'configs/splits/cifar10_split.json',download=False,augmentation=build_augmentation(condition))
                require(data.split.split_id==SPLIT_ID and np.allclose(data.mean,MEAN,rtol=0,atol=1e-9) and np.allclose(data.std,STD,rtol=0,atol=1e-9),'Preprocessing mismatch')
                views=(data.train,data.validation,data.clean_train)
                prep=dict(mean=data.mean,std=data.std,split_id=data.split.split_id)
            else:
                views=synthetic_views(condition)
                prep=dict(mean=(.5,)*3,std=(.25,)*3,split_id='synthetic-only')
            for seed in (SEEDS if mode=='train' else (42,)):
                relative=Path(condition)/str(seed)
                active=dict(condition=condition,seed=seed)
                save_json(output/'progress.json',dict(completed_runs=entries,active_run=active))
                metadata=dict(mode=mode,condition=condition,seed=seed,run_id=run_id,source_commit=source_commit,preprocessing=prep)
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
        write_csv(output/'epoch_metrics.csv',all_rows)
        write_csv(output/'selected_metrics.csv',selected)
        selection=dict(run_id=run_id,mode=mode,entries=entries)
        save_json(output/'selection_manifest.json',selection)
        save_json(output/'run_summary.json',dict(run_id=run_id,mode=mode,completed=True,run_count=len(selected),epoch_rows=len(all_rows),selection_sha256=digest_json(selection),official_test_access=False))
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
