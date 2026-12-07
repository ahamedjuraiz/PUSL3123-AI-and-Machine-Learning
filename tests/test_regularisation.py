"""Synthetic regression checks for the frozen Exercise 3 conditions."""
from pathlib import Path

import numpy as np
import pytest
import torch
from PIL import Image
from torch import nn
from torch.utils.data import Dataset
from torchvision import transforms

from src import dataset
from src.models.cnn import BaselineCNN
from src.models.regularised_cnn import DropoutCNN
from src.regularisation import build_augmentation
from src.training import make_optimizer
from src.utils import count_trainable_parameters, load_config, seed_everything

ROOT = Path(__file__).resolve().parents[1]


@pytest.fixture
def conditions():
    return {c['id']: c for c in load_config(ROOT / 'configs/exercise3.yaml')['conditions']}


def test_frozen_settings(conditions):
    cfg = load_config(ROOT / 'configs/exercise3.yaml')
    common = load_config(ROOT / 'configs/baseline.yaml')
    assert set(conditions) == {'E3-BASE', 'E3-DROPOUT', 'E3-AUG'}
    assert conditions['E3-BASE']['reference_only'] is True
    assert all(conditions[c]['reference_only'] is False for c in ('E3-DROPOUT', 'E3-AUG'))
    assert conditions['E3-DROPOUT']['dropout'] == {'p': 0.5, 'location': 'after_flatten_before_classifier'}
    assert conditions['E3-AUG']['dropout'] is None
    assert conditions['E3-BASE']['dropout'] is None
    assert cfg['augmentation_training_only'] is True
    assert cfg['clean_training_evaluation'] is True
    assert cfg['held_out_evaluation'] is False
    assert common['dataset'] == dict(train_size=45000, validation_size=5000, split_seed=42, augmentation=False)
    assert common['loader'] == dict(batch_size=128, num_workers=0)
    assert common['training']['run_seeds'] == [42, 123, 2026]
    assert common['training']['epochs'] == 10
    assert common['training']['deterministic'] is True
    assert common['training']['optimizer'] == dict(name='Adam', learning_rate=0.001, weight_decay=0.0)


@pytest.mark.parametrize('condition,factory', [('E3-BASE', BaselineCNN), ('E3-DROPOUT', DropoutCNN), ('E3-AUG', BaselineCNN)])
def test_architecture(condition, factory, conditions):
    model = factory()
    layers = [m for m in model.modules() if any(p.requires_grad for p in m.parameters(recurse=False))]
    assert [type(m) for m in layers] == [nn.Conv2d, nn.Conv2d, nn.Linear]
    assert [m.out_channels for m in layers[:2]] == [32, 64]
    assert count_trainable_parameters(model) == conditions[condition]['expected_parameters'] == 60362
    dropouts = [m for m in model.modules() if isinstance(m, nn.Dropout)]
    assert len(dropouts) == int(condition == 'E3-DROPOUT')
    model.eval()
    with torch.no_grad():
        logits = model(torch.ones(2, 3, 32, 32))
    assert logits.shape == (2, 10) and torch.isfinite(logits).all()


def test_dropout_modes_and_placement():
    seed_everything(42)
    model = DropoutCNN()
    assert model.dropout.p == 0.5
    model.train()
    ones = torch.ones(4, 4096)
    result = model.dropout(ones)
    assert set(result.unique().tolist()) == {0., 2.}
    model.eval()
    assert torch.equal(model.dropout(ones), ones)
    events = []
    def record(name):
        def hook(module, inputs, output):
            events.append((name, inputs[0].detach().clone(), output.detach().clone()))
        return hook
    handles = [model.features.register_forward_hook(record('features')), model.dropout.register_forward_hook(record('dropout')), model.classifier.register_forward_hook(record('classifier'))]
    try:
        model.train()
        model(torch.ones(2, 3, 32, 32))
    finally:
        for handle in handles:
            handle.remove()
    assert [e[0] for e in events] == ['features', 'dropout', 'classifier']
    assert events[1][1].shape == (2, 4096)
    assert torch.equal(events[0][2].flatten(1), events[1][1])
    assert torch.equal(events[1][2], events[2][1])


def test_eval_baseline_equivalence():
    seed_everything(42)
    model, baseline = DropoutCNN(), BaselineCNN()
    baseline.load_state_dict(model.state_dict(), strict=True)
    model.eval()
    baseline.eval()
    x = torch.randn(2, 3, 32, 32)
    with torch.no_grad():
        torch.testing.assert_close(model(x), baseline(x), rtol=0, atol=0)


@pytest.mark.parametrize('factory', [DropoutCNN, BaselineCNN])
def test_finite_gradients_and_optimizer_updates(factory):
    seed_everything(42)
    model = factory().train()
    optimizer = make_optimizer(model, name='Adam', learning_rate=0.001, weight_decay=0.0)
    before = [p.detach().clone() for p in model.parameters()]
    optimizer.zero_grad()
    loss = nn.CrossEntropyLoss()(model(torch.randn(4, 3, 32, 32)), torch.arange(4))
    assert torch.isfinite(loss)
    loss.backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    optimizer.step()
    assert all(torch.isfinite(p).all() for p in model.parameters())
    assert any(not torch.equal(p, old) for p, old in zip(model.parameters(), before))


def test_augmentation_settings(conditions):
    assert build_augmentation('E3-BASE') is None
    assert build_augmentation('E3-DROPOUT') is None
    assert conditions['E3-BASE']['augmentation'] is None
    assert conditions['E3-DROPOUT']['augmentation'] is None
    aug = build_augmentation('E3-AUG')
    assert isinstance(aug, transforms.Compose) and len(aug.transforms) == 2
    crop, flip = aug.transforms
    assert isinstance(crop, transforms.RandomCrop)
    assert isinstance(flip, transforms.RandomHorizontalFlip)
    assert tuple(crop.size) == (32, 32)
    actual = [dict(name='RandomCrop', size=32, padding=crop.padding, padding_mode=crop.padding_mode, fill=crop.fill), dict(name='RandomHorizontalFlip', p=flip.p)]
    assert actual == conditions['E3-AUG']['augmentation'] == [dict(name='RandomCrop', size=32, padding=4, padding_mode='constant', fill=0), dict(name='RandomHorizontalFlip', p=0.5)]
    with pytest.raises(ValueError):
        build_augmentation('INVALID')


def test_transform_order_and_seed():
    aug = build_augmentation('E3-AUG')
    train, clean = dataset.make_transforms((.5,)*3, (.25,)*3, augmentation=aug)
    assert train.transforms[0] is aug
    assert [type(t) for t in train.transforms] == [transforms.Compose, transforms.ToTensor, transforms.Normalize]
    assert [type(t) for t in clean.transforms] == [transforms.ToTensor, transforms.Normalize]
    pixels = np.arange(32*32*3, dtype=np.int64).reshape(32,32,3).astype(np.uint8)
    image = Image.fromarray(pixels)
    seed_everything(42)
    first = train(image)
    seed_everything(42)
    assert torch.equal(first, train(image))
    variants = [train(image) for _ in range(16)]
    assert any(not torch.equal(first, v) for v in variants)
    assert all(v.shape == (3,32,32) and torch.isfinite(v).all() for v in variants)
    assert torch.equal(clean(image), clean(image))
    assert np.array_equal(np.asarray(image), pixels)


def test_saved_split():
    path = ROOT / 'configs/splits/cifar10_split.json'
    before = path.read_bytes()
    split = dataset.load_or_create_split(path, 50000, train_size=45000, validation_size=5000, split_seed=42)
    train, val = set(split.train_indices), set(split.validation_indices)
    assert len(train) == 45000 and len(val) == 5000
    assert train.isdisjoint(val) and train | val == set(range(50000))
    assert split.split_id == load_config(ROOT / 'configs/exercise3.yaml')['split_id'] == '6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f'
    assert path.read_bytes() == before


def test_actual_augmentation_isolated(monkeypatch, tmp_path):
    split = dataset.make_split(7, train_size=5, validation_size=2)
    values = dict(zip(split.train_indices, [10,20,30,40,50]))
    class SyntheticCIFAR(Dataset):
        def __init__(self, root, *, train, transform, download):
            assert train and not download
            self.transform = transform
        def __len__(self):
            return 7
        def __getitem__(self, index):
            image = Image.fromarray(np.full((32,32,3), values.get(index,240), dtype=np.uint8))
            return self.transform(image), index
    calls = []
    aug = build_augmentation('E3-AUG')
    def tracked(image):
        calls.append(True)
        return aug(image)
    monkeypatch.setattr(dataset, '_CIFAR10Training', SyntheticCIFAR)
    data = dataset.prepare_cifar10(tmp_path, tmp_path/'split.json', train_size=5, validation_size=2, download=False, augmentation=tracked)
    assert data.split == split
    assert data.mean == pytest.approx([30/255]*3)
    assert data.std == pytest.approx([np.std(list(values.values()))/255]*3)
    assert not calls
    clean, label = data.clean_train[0]
    val, val_label = data.validation[0]
    assert not calls
    x, train_label = data.train[0]
    assert x.shape == (3,32,32) and torch.isfinite(x).all()
    assert label == train_label == split.train_indices[0]
    assert val_label == split.validation_indices[0]
    assert torch.equal(clean, data.clean_train[0][0])
    assert torch.equal(val, data.validation[0][0])
    assert calls == [True]
