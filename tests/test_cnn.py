import pytest
import torch
from torch import nn
from torch.utils.data import TensorDataset

from src.dataset import make_loader
from src.evaluation import evaluate_classifier, experiment_metrics
from src.models.cnn import BaselineCNN
from src.training import fit, load_checkpoint, make_optimizer
from src.utils import count_trainable_parameters, seed_everything


def test_baseline_architecture_and_logits():
    model = BaselineCNN()
    layers = [m for m in model.modules() if any(p.requires_grad for p in m.parameters(recurse=False))]
    assert [type(m) for m in layers] == [nn.Conv2d, nn.Conv2d, nn.Linear]
    assert [sum(p.numel() for p in m.parameters()) for m in layers] == [896, 18496, 40970]
    assert count_trainable_parameters(model) == 60362
    assert not any(isinstance(m, (nn.Dropout, nn.Dropout2d, nn.BatchNorm2d, nn.Softmax))
                   for m in model.modules())
    images = torch.randn(3, 3, 32, 32)
    assert model.features(images).shape == (3, 64, 8, 8)
    logits = model(images)
    assert logits.shape == (3, 10) and torch.isfinite(logits).all()
    nn.CrossEntropyLoss()(logits, torch.tensor([0, 4, 9])).backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())


def test_width_configuration():
    model = BaselineCNN(channels=(8, 16))
    assert model(torch.zeros(1, 3, 32, 32)).shape == (1, 10)
    assert count_trainable_parameters(model) == 11642
    with pytest.raises(ValueError):
        BaselineCNN(channels=(8, 0))
    with pytest.raises(ValueError):
        BaselineCNN(channels=(8, 16, 32))


def test_shared_framework_checkpoint_and_metrics(tmp_path):
    seed_everything(42)
    device = torch.device("cpu")
    images = torch.randn(12, 3, 32, 32)
    labels = torch.arange(12) % 10
    train = make_loader(TensorDataset(images[:8], labels[:8]), batch_size=4, shuffle=True)
    validation = make_loader(TensorDataset(images[8:], labels[8:]), batch_size=3)
    model = BaselineCNN().to(device)
    before = model.features[0].weight.detach().clone()
    checkpoint = tmp_path / "best.pt"
    history = tmp_path / "history.json"
    run = fit(model, train, validation, make_optimizer(model), device, epochs=2,
              checkpoint_path=checkpoint, history_path=history)
    assert len(run.history) == 2 and checkpoint.is_file() and history.is_file()
    assert not torch.equal(before, model.features[0].weight)
    best = max(record.validation.accuracy for record in run.history)
    expected = next(record.epoch for record in run.history if record.validation.accuracy == best)
    assert run.selected_epoch == expected
    details = load_checkpoint(checkpoint, model)
    assert details["epoch"] == expected
    selected = evaluate_classifier(model, validation, device)
    assert selected.accuracy == pytest.approx(best)
    assert selected.loss == pytest.approx(run.history[expected - 1].validation.loss)
    metrics = experiment_metrics(run, clean_train=evaluate_classifier(model, train, device))
    assert metrics["trainable_parameters"] == 60362 and metrics["test_accuracy"] is None
