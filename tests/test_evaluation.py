import csv
from pathlib import Path
from types import SimpleNamespace

import pytest
import torch
from torch import nn
from torch.utils.data import TensorDataset

from src.dataset import make_loader
from src.evaluation import (
    ClassificationMetrics,
    evaluate_clean_training,
    evaluate_validation,
    experiment_metrics,
    generalisation_gap_pp,
)
from src.training import EpochRecord, TrainingRun, validate_one_epoch


def test_validation_metrics_are_sample_weighted_and_disable_gradients():
    class CheckedModel(nn.Module):
        def forward(self, inputs):
            assert not self.training and not torch.is_grad_enabled()
            return inputs

    inputs = torch.tensor([[3., 0.], [3., 0.], [0., 4.]])
    labels = torch.tensor([0, 0, 0])
    loader = make_loader(TensorDataset(inputs, labels), batch_size=2)
    model = CheckedModel()
    stats = validate_one_epoch(model, loader, torch.device("cpu"))
    assert stats.samples == 3
    assert stats.accuracy == pytest.approx(2 / 3)
    assert stats.loss == pytest.approx(nn.functional.cross_entropy(inputs, labels).item())


def test_development_evaluation_uses_separate_views():
    inputs = torch.tensor([[4., 0.], [4., 0.]])
    data = SimpleNamespace(
        clean_train=TensorDataset(inputs, torch.tensor([0, 0])),
        validation=TensorDataset(inputs, torch.tensor([0, 1])),
    )
    device = torch.device("cpu")
    assert evaluate_clean_training(nn.Identity(), data, device).accuracy == 1
    assert evaluate_validation(nn.Identity(), data, device).accuracy == 0.5


def test_csv_metrics_use_selected_epoch_and_percentage_points():
    clean = ClassificationMetrics(0.4, 0.9, 10)
    held_out = ClassificationMetrics(0.6, 0.8, 10)
    validation = ClassificationMetrics(0.5, 0.85, 20)
    run = TrainingRun((EpochRecord(1, clean, validation), EpochRecord(2, held_out, held_out)),
                      1, 12, 0.5)
    row = experiment_metrics(run, clean_train=clean, held_out_test=held_out)
    with (Path(__file__).resolve().parents[1] / "experiment_results.csv").open() as stream:
        columns = next(csv.reader(stream))
    assert row.keys() <= set(columns)
    assert row["selected_epoch"] == 1
    assert row["train_loss"] == clean.loss
    assert row["validation_loss"] == validation.loss
    assert row["validation_accuracy"] == 85
    assert row["clean_train_accuracy"] == 90
    assert row["test_accuracy"] == 80
    assert row["generalisation_gap_pp"] == pytest.approx(10)
    assert generalisation_gap_pp(clean, held_out) == pytest.approx(10)
    assert experiment_metrics(run)["test_accuracy"] is None


def test_explicit_held_out_entry_point_reuses_training_statistics(monkeypatch, tmp_path):
    import numpy as np
    from PIL import Image

    from src import evaluation

    calls = []

    def synthetic_partition(root, *, train, transform, download):
        calls.append((root, train, download))
        image = Image.fromarray(np.full((32, 32, 3), 255, dtype=np.uint8))
        return [(transform(image), 0)]

    class CheckedModel(nn.Module):
        def forward(self, inputs):
            assert inputs.shape == (1, 3, 32, 32)
            assert torch.all(inputs == 2)
            return torch.tensor([[4., 0.]])

    monkeypatch.setattr(evaluation.datasets, "CIFAR10", synthetic_partition)
    data = SimpleNamespace(mean=(0.5,) * 3, std=(0.25,) * 3)
    metrics = evaluation.evaluate_held_out_test(CheckedModel(), tmp_path, data, torch.device("cpu"))
    assert metrics.accuracy == 1
    assert calls == [(tmp_path, False, False)]
