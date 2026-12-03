import json

import numpy as np
import pytest
import torch
from PIL import Image
from torch.utils.data import Dataset

from src import dataset
from src.dataset import load_or_create_split, make_loader, make_split, prepare_cifar10


def test_default_split_is_deterministic_disjoint_and_exhaustive():
    first = make_split(50_000)
    assert first == make_split(50_000)
    assert len(first.train_indices) == 45_000
    assert len(first.validation_indices) == 5_000
    assert set(first.train_indices).isdisjoint(first.validation_indices)
    assert set(first.train_indices + first.validation_indices) == set(range(50_000))
    assert first.split_id != make_split(50_000, split_seed=2).split_id


def test_split_round_trip_and_validation(tmp_path):
    path = tmp_path / "split.json"
    options = {"train_size": 8, "validation_size": 2}
    split = load_or_create_split(path, 10, **options)
    saved = json.loads(path.read_text())
    assert saved["train_indices"] == list(split.train_indices)
    assert saved["validation_indices"] == list(split.validation_indices)
    assert saved["split_id"] == split.split_id
    assert load_or_create_split(path, 10, **options) == split

    with pytest.raises(ValueError, match="seed or identifier"):
        load_or_create_split(path, 10, split_seed=43, **options)

    saved["validation_indices"][0] = saved["train_indices"][0]
    path.write_text(json.dumps(saved))
    with pytest.raises(ValueError, match="Invalid split"):
        load_or_create_split(path, 10, **options)
    with pytest.raises(ValueError, match="cover the partition"):
        make_split(9, **options)


def test_preprocessing_fits_only_training_pixels_and_separates_views(monkeypatch, tmp_path):
    split = make_split(7, train_size=5, validation_size=2)
    training_values = dict(zip(split.train_indices, [10, 20, 30, 40, 50]))

    class SyntheticCIFAR(Dataset):
        def __init__(self, root, *, train, transform, download):
            assert train and not download
            self.transform = transform

        def __len__(self):
            return 7

        def __getitem__(self, index):
            value = training_values.get(index, 240)
            image = Image.fromarray(np.full((32, 32, 3), value, dtype=np.uint8))
            return self.transform(image), index

    augmentation_calls = []

    def augment(image):
        augmentation_calls.append(True)
        return Image.fromarray(np.zeros((32, 32, 3), dtype=np.uint8))

    monkeypatch.setattr(dataset, "_CIFAR10Training", SyntheticCIFAR)
    data = prepare_cifar10(tmp_path, tmp_path / "split.json", train_size=5,
                           validation_size=2, augmentation=augment)
    assert data.mean == pytest.approx([30 / 255] * 3)
    assert data.std == pytest.approx([np.std([10, 20, 30, 40, 50]) / 255] * 3)
    assert not augmentation_calls

    clean, clean_label = data.clean_train[0]
    augmented, train_label = data.train[0]
    validation, validation_label = data.validation[0]
    assert clean_label == train_label == split.train_indices[0]
    assert validation_label == split.validation_indices[0]
    assert clean.shape == augmented.shape == validation.shape == (3, 32, 32)
    assert not torch.equal(clean, augmented)
    assert torch.equal(validation, data.validation[0][0])
    assert augmentation_calls == [True]


def test_loader_seeding_keeps_incomplete_batch():
    first = list(make_loader(list(range(9)), batch_size=4, shuffle=True, seed=5))
    second = list(make_loader(list(range(9)), batch_size=4, shuffle=True, seed=5))
    assert [len(batch) for batch in first] == [4, 4, 1]
    assert torch.equal(torch.cat(first), torch.cat(second))


def test_development_integrity_checks_only_training_files(monkeypatch, tmp_path):
    checked = []

    def check(path, checksum):
        checked.append((str(path).rsplit("/", 1)[-1], checksum))
        return True

    monkeypatch.setattr("torchvision.datasets.cifar.check_integrity", check)
    partition = dataset._CIFAR10Training.__new__(dataset._CIFAR10Training)
    partition.root = tmp_path
    assert partition._check_integrity()
    assert checked == [tuple(entry) for entry in partition.train_list]
