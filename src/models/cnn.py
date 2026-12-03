"""Three-trainable-layer CIFAR-10 baseline for Exercise 2."""

from torch import nn


class BaselineCNN(nn.Module):
    """Two 3x3 convolutions and one linear classifier; raw class logits."""

    def __init__(self, channels=(32, 64)):
        super().__init__()
        if len(channels) != 2 or any(type(c) is not int or c <= 0 for c in channels):
            raise ValueError("Specify exactly two positive integer channel widths")
        first, second = channels
        self.features = nn.Sequential(
            nn.Conv2d(3, first, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
            nn.Conv2d(first, second, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
        )
        self.classifier = nn.Linear(second * 8 * 8, 10)

    def forward(self, images):
        features = self.features(images)
        return self.classifier(features.flatten(start_dim=1))
