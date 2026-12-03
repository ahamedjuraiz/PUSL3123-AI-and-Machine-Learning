import torch
from torch import nn

from src.mlp import CIFAR10MLP
from src.utils import count_trainable_parameters, seed_everything


def test_mlp_architecture_and_parameter_count():
    model = CIFAR10MLP()
    trainable_layers = [
        module for module in model.modules()
        if any(p.requires_grad for p in module.parameters(recurse=False))
    ]
    assert len(trainable_layers) == 3
    assert all(isinstance(module, nn.Linear) for module in trainable_layers)
    assert [(m.in_features, m.out_features) for m in trainable_layers] == [
        (3072, 512), (512, 256), (256, 10)
    ]
    assert count_trainable_parameters(model) == 1_707_274
    assert model(torch.zeros(3, 3, 32, 32)).shape == (3, 10)


def test_mlp_raw_logits_and_gradients():
    seed_everything(42)
    model = CIFAR10MLP()
    with torch.no_grad():
        model.classifier[-1].weight.zero_()
        model.classifier[-1].bias.copy_(torch.arange(10, dtype=torch.float32) - 5)
    images = torch.randn(4, 3, 32, 32)
    logits = model(images)
    assert torch.equal(logits[0], torch.arange(10, dtype=torch.float32) - 5)
    model = CIFAR10MLP()
    loss = nn.CrossEntropyLoss()(model(images), torch.tensor([0, 1, 2, 3]))
    loss.backward()
    assert torch.isfinite(loss)
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
