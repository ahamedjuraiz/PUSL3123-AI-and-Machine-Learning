import json
import random

import numpy as np
import pytest
import torch
from torch import nn
from torch.utils.data import TensorDataset

from src.dataset import make_loader
from src.training import fit, load_checkpoint, make_optimizer, train_one_epoch
from src.utils import count_trainable_parameters, seed_everything, select_device


def test_seed_initialisation_and_parameter_count():
    seed_everything(123)
    first = (random.random(), np.random.rand(), torch.rand(3))
    seed_everything(123)
    assert (random.random(), np.random.rand()) == first[:2]
    assert torch.equal(torch.rand(3), first[2])

    model = nn.Sequential(nn.Linear(3, 4), nn.Linear(4, 2))
    model[0].requires_grad_(False)
    assert count_trainable_parameters(model) == 10
    assert select_device("cpu") == torch.device("cpu")


def test_training_metrics_are_sample_weighted():
    class CheckedLinear(nn.Linear):
        def forward(self, inputs):
            assert self.training and torch.is_grad_enabled()
            return super().forward(inputs)

    inputs = torch.tensor([[3., 0.], [3., 0.], [0., 4.]])
    targets = torch.tensor([0, 0, 0])
    loader = make_loader(TensorDataset(inputs, targets), batch_size=2)
    model = CheckedLinear(2, 2, bias=False)
    with torch.no_grad():
        model.weight.copy_(torch.eye(2))
    model.eval()
    optimizer = make_optimizer(model, name="SGD", learning_rate=0)
    metrics = train_one_epoch(model, loader, optimizer, torch.device("cpu"))
    assert metrics.samples == 3
    assert metrics.accuracy == pytest.approx(2 / 3)
    assert metrics.loss == pytest.approx(nn.functional.cross_entropy(inputs, targets).item())


def test_short_run_records_history_and_restores_earliest_best_checkpoint(tmp_path):
    seed_everything(42)
    device = select_device("cpu")
    model = nn.Linear(2, 2)
    with torch.no_grad():
        model.weight.zero_()
        model.bias.copy_(torch.tensor([1., 0.]))
    loader = make_loader(TensorDataset(torch.ones(5, 2), torch.zeros(5, dtype=torch.long)),
                         batch_size=3)
    checkpoint_path = tmp_path / "best.pt"
    history_path = tmp_path / "history.json"
    optimizer = make_optimizer(model)
    run = fit(model, loader, loader, optimizer, device, epochs=2,
              checkpoint_path=checkpoint_path, history_path=history_path, metadata={"seed": 42})

    assert run.selected_epoch == 1
    assert len(run.history) == 2
    assert run.history[1].train.loss < run.history[0].train.loss
    assert all(record.validation.accuracy == 1 for record in run.history)
    assert json.loads(history_path.read_text())["selected_epoch"] == 1

    restored = nn.Linear(2, 2)
    restored_optimizer = make_optimizer(restored)
    details = load_checkpoint(checkpoint_path, restored, optimizer=restored_optimizer)
    assert details["epoch"] == 1
    assert details["metadata"] == {"seed": 42}
    assert details["validation"]["samples"] == 5
    assert not torch.equal(restored.weight, model.weight)
    assert restored_optimizer.state[restored.weight]["step"].item() == 2
    expected_loss = nn.functional.cross_entropy(restored(torch.ones(5, 2)),
                                               torch.zeros(5, dtype=torch.long))
    assert expected_loss.item() == pytest.approx(run.history[0].validation.loss)


def test_fit_requires_an_explicit_epoch_budget(tmp_path):
    model = nn.Linear(2, 2)
    with pytest.raises(ValueError, match="positive integer epoch budget"):
        fit(model, None, None, make_optimizer(model), select_device("cpu"), epochs=None,
            checkpoint_path=tmp_path / "best.pt")


def test_nonfinite_training_loss_stops_before_update_or_checkpoint(tmp_path):
    model = nn.Linear(2, 2)
    loader = make_loader(TensorDataset(torch.full((4, 2), float("nan")),
                                     torch.zeros(4, dtype=torch.long)), batch_size=2)
    before = {name: value.clone() for name, value in model.state_dict().items()}
    optimizer = make_optimizer(model)
    path = tmp_path / "invalid.pt"
    with pytest.raises(FloatingPointError, match="Non-finite training loss"):
        fit(model, loader, loader, optimizer, torch.device("cpu"), epochs=1,
            checkpoint_path=path, history_path=tmp_path / "history.json")
    assert not path.exists()
    assert not (tmp_path / "history.json").exists()
    assert not optimizer.state
    assert all(torch.equal(value, before[name]) for name, value in model.state_dict().items())


def test_nonfinite_validation_loss_prevents_checkpoint(tmp_path):
    model = nn.Linear(2, 2)
    labels = torch.zeros(4, dtype=torch.long)
    train = make_loader(TensorDataset(torch.ones(4, 2), labels), batch_size=2)
    validation = make_loader(TensorDataset(torch.full((4, 2), float("nan")), labels), batch_size=2)
    path = tmp_path / "invalid.pt"
    with pytest.raises(FloatingPointError, match="Non-finite classification loss"):
        fit(model, train, validation, make_optimizer(model), torch.device("cpu"),
            epochs=1, checkpoint_path=path, history_path=tmp_path / "history.json")
    assert not path.exists()
    assert not (tmp_path / "history.json").exists()
