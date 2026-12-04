"""Frozen Exercise 4 depth variants; the Exercise 2 baseline stays unchanged."""

from torch import nn


class DepthCNN(nn.Module):
    """Two, three or four convolutions with fixed widths and classifier."""

    def __init__(self, depth=2):
        super().__init__()
        if type(depth) is not int or depth not in (2, 3, 4):
            raise ValueError("Depth must be 2, 3 or 4 convolutions")
        self.depth = depth
        layers = [
            nn.Conv2d(3, 32, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
            nn.MaxPool2d(kernel_size=2, stride=2),
            nn.Conv2d(32, 64, kernel_size=3, stride=1, padding=1),
            nn.ReLU(),
        ]
        for _ in range(depth - 2):
            layers.extend([
                nn.Conv2d(64, 64, kernel_size=3, stride=1, padding=1),
                nn.ReLU(),
            ])
        layers.append(nn.MaxPool2d(kernel_size=2, stride=2))
        self.features = nn.Sequential(*layers)
        self.classifier = nn.Linear(64 * 8 * 8, 10)

    def forward(self, images):
        return self.classifier(self.features(images).flatten(start_dim=1))


def depth_macs(depth):
    """Analytical MACs per RGB 32x32 image; convolution and linear only."""
    if type(depth) is not int or depth not in (2, 3, 4):
        raise ValueError("Depth must be 2, 3 or 4 convolutions")
    return 32 * 32 * 3 * 9 * 32 + 16 * 16 * 32 * 9 * 64 + (depth - 2) * 16 * 16 * 64 * 9 * 64 + 4096 * 10
