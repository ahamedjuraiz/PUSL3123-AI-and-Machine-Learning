"""Architecture, complexity, gradient and baseline-equivalence regression tests."""

import pytest
import torch
from torch import nn

from src.models.cnn import BaselineCNN
from src.models.depth_cnn import DepthCNN, depth_macs


@pytest.mark.parametrize("depth,parameters", [(2, 60362), (3, 97290), (4, 134218)])
def test_depth_architecture(depth, parameters):
    model = DepthCNN(depth)
    convs = [m for m in model.features if isinstance(m, nn.Conv2d)]
    expected = [(3, 32), (32, 64)] + [(64, 64)] * (depth - 2)
    assert [(m.in_channels, m.out_channels) for m in convs] == expected
    assert all(m.kernel_size == (3, 3) and m.stride == (1, 1)
               and m.padding == (1, 1) and m.bias is not None for m in convs)
    layers = list(model.features)
    assert [type(m) for m in layers] == [
        nn.Conv2d, nn.ReLU, nn.MaxPool2d, nn.Conv2d, nn.ReLU
    ] + [nn.Conv2d, nn.ReLU] * (depth - 2) + [nn.MaxPool2d]
    assert all(m.kernel_size == 2 and m.stride == 2
               for m in layers if isinstance(m, nn.MaxPool2d))
    assert sum(isinstance(m, (nn.Conv2d, nn.Linear)) for m in model.modules()) == depth + 1
    assert model.classifier.in_features == 4096 and model.classifier.out_features == 10
    assert sum(p.numel() for p in model.parameters() if p.requires_grad) == parameters
    x = torch.randn(2, 3, 32, 32)
    assert model.features(x).shape == (2, 64, 8, 8)
    assert model(x).shape == (2, 10)


@pytest.mark.parametrize("depth", [2, 3, 4])
def test_gradients_update_and_macs(depth):
    torch.manual_seed(42)
    model = DepthCNN(depth)
    measured = []
    def count(module, inputs, output):
        if isinstance(module, nn.Conv2d):
            measured.append(output.shape[-2] * output.shape[-1] * module.out_channels
                            * (module.in_channels // module.groups) * module.kernel_size[0]
                            * module.kernel_size[1])
        else:
            measured.append(module.in_features * module.out_features)
    hooks = [m.register_forward_hook(count) for m in model.modules()
             if isinstance(m, (nn.Conv2d, nn.Linear))]
    x = torch.randn(2, 3, 32, 32)
    y = torch.tensor([0, 1])
    optimizer = torch.optim.Adam(model.parameters(), lr=0.001)
    before = model.features[0].weight.detach().clone()
    logits = model(x)
    for hook in hooks:
        hook.remove()
    assert sum(measured) == depth_macs(depth)
    loss = nn.CrossEntropyLoss()(logits, y)
    assert torch.isfinite(loss)
    loss.backward()
    assert all(p.grad is not None and torch.isfinite(p.grad).all() for p in model.parameters())
    optimizer.step()
    assert not torch.equal(before, model.features[0].weight)


def test_d2_identical_to_baseline():
    torch.manual_seed(123)
    baseline = BaselineCNN()
    torch.manual_seed(123)
    depth = DepthCNN(2)
    assert baseline.state_dict().keys() == depth.state_dict().keys()
    assert all(torch.equal(v, depth.state_dict()[k]) for k, v in baseline.state_dict().items())
    x = torch.randn(2, 3, 32, 32)
    baseline.eval()
    depth.eval()
    with torch.inference_mode():
        assert torch.equal(baseline(x), depth(x))


@pytest.mark.parametrize("depth", [0, 1, 5, 2.0, True, None])
def test_invalid_depth(depth):
    with pytest.raises(ValueError):
        DepthCNN(depth)
    with pytest.raises(ValueError):
        depth_macs(depth)
