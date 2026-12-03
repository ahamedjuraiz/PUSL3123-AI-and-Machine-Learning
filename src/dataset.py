"""Official CIFAR-10 partitions, persisted splits and preprocessing."""

import hashlib
import json
import random
from copy import copy
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import torch
from torch.utils.data import DataLoader, Dataset, Subset
from torchvision import datasets, transforms

from .utils import atomic_output


class _CIFAR10Training(datasets.CIFAR10):
    # torchvision checks both file lists even when train=True.
    test_list = []


@dataclass(frozen=True)
class Split:
    train_indices: tuple[int, ...]
    validation_indices: tuple[int, ...]
    seed: int

    @property
    def split_id(self):
        """Hash the ordered indices using a stable JSON representation."""
        indices = [self.train_indices, self.validation_indices]
        return hashlib.sha256(json.dumps(indices, separators=(",", ":")).encode()).hexdigest()


@dataclass(frozen=True)
class DevelopmentData:
    train: Dataset
    validation: Dataset
    clean_train: Dataset
    split: Split
    mean: tuple[float, ...]
    std: tuple[float, ...]


def make_split(dataset_size, *, train_size=45_000, validation_size=5_000, split_seed=42):
    """Partition every index once using a local seeded generator."""
    if min(train_size, validation_size) <= 0 or train_size + validation_size != dataset_size:
        raise ValueError("Train and validation sizes must be positive and cover the partition")
    generator = torch.Generator().manual_seed(split_seed)
    indices = torch.randperm(dataset_size, generator=generator).tolist()
    return Split(tuple(indices[:train_size]), tuple(indices[train_size:]), split_seed)


def load_or_create_split(path, dataset_size, *, train_size=45_000,
                         validation_size=5_000, split_seed=42):
    """Verify and reuse the exact saved split, or persist a new one."""
    path = Path(path)
    if min(train_size, validation_size) <= 0 or train_size + validation_size != dataset_size:
        raise ValueError("Train and validation sizes must be positive and cover the partition")
    if path.exists():
        saved = json.loads(path.read_text(encoding="utf-8"))
        train_indices = saved["train_indices"]
        validation_indices = saved["validation_indices"]
        indices = train_indices + validation_indices
        split = Split(tuple(train_indices), tuple(validation_indices), saved["seed"])
        if (len(train_indices) != train_size or len(validation_indices) != validation_size
                or any(type(index) is not int for index in indices)
                or set(indices) != set(range(dataset_size))):
            raise ValueError(f"Invalid split indices in {path}")
        if split.seed != split_seed or split.split_id != saved["split_id"]:
            raise ValueError(f"Split seed or identifier mismatch in {path}")
        return split

    split = make_split(dataset_size, train_size=train_size,
                       validation_size=validation_size, split_seed=split_seed)
    record = {"train_indices": split.train_indices,
              "validation_indices": split.validation_indices,
              "seed": split.seed, "split_id": split.split_id}
    try:
        with atomic_output(path, overwrite=False) as temporary:
            temporary.write_text(json.dumps(record) + "\n", encoding="utf-8")
    except FileExistsError:
        return load_or_create_split(path, dataset_size, train_size=train_size,
                                    validation_size=validation_size, split_seed=split_seed)
    return split


def channel_statistics(training_subset, *, batch_size=256):
    """Return pixel-weighted channel mean and population standard deviation."""
    total = squares = None
    pixels = 0
    for images, _ in DataLoader(training_subset, batch_size=batch_size):
        images = images.to(torch.float64)
        batch_total = images.sum(dim=(0, 2, 3))
        batch_squares = images.square().sum(dim=(0, 2, 3))
        total = batch_total if total is None else total + batch_total
        squares = batch_squares if squares is None else squares + batch_squares
        pixels += images.shape[0] * images.shape[2] * images.shape[3]
    if pixels == 0:
        raise ValueError("Cannot fit channel statistics on an empty training subset")
    mean = total / pixels
    std = (squares / pixels - mean.square()).clamp_min(0).sqrt()
    return tuple(mean.tolist()), tuple(std.tolist())


def make_transforms(mean, std, *, augmentation=None):
    """Build training and deterministic evaluation transforms.

    An optional augmentation callable receives a PIL image before tensor conversion.
    """
    if any(value <= 0 for value in std):
        raise ValueError("Normalisation requires positive channel standard deviations")
    evaluation_steps = [transforms.ToTensor(), transforms.Normalize(mean, std)]
    training_steps = evaluation_steps if augmentation is None else [augmentation, *evaluation_steps]
    return transforms.Compose(training_steps), transforms.Compose(evaluation_steps)


def prepare_cifar10(root, split_path, *, train_size=45_000, validation_size=5_000,
                    split_seed=42, download=False, augmentation=None):
    """Load the official training partition and create its three development views."""
    raw = _CIFAR10Training(root, train=True, transform=transforms.ToTensor(), download=download)
    split = load_or_create_split(split_path, len(raw), train_size=train_size,
                                 validation_size=validation_size, split_seed=split_seed)
    mean, std = channel_statistics(Subset(raw, split.train_indices))
    train_transform, eval_transform = make_transforms(mean, std, augmentation=augmentation)
    train_view = copy(raw)
    train_view.transform = train_transform
    raw.transform = eval_transform
    return DevelopmentData(Subset(train_view, split.train_indices),
                           Subset(raw, split.validation_indices),
                           Subset(raw, split.train_indices), split, mean, std)


def _seed_worker(worker_id):
    worker_seed = torch.initial_seed() % (2**32)
    np.random.seed(worker_seed)
    random.seed(worker_seed)


def make_loader(dataset, *, batch_size=128, shuffle=False, seed=42, num_workers=0,
                pin_memory=False):
    """Create a seeded loader that keeps incomplete final batches."""
    return DataLoader(dataset, batch_size=batch_size, shuffle=shuffle,
                      num_workers=num_workers, pin_memory=pin_memory, drop_last=False,
                      worker_init_fn=_seed_worker, generator=torch.Generator().manual_seed(seed))
