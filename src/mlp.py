"""Three-trainable-layer MLP for CIFAR-10 (Exercise 1)."""

from torch import nn


class CIFAR10MLP(nn.Module):
    """Flatten RGB images and return ten unnormalised class logits."""

    def __init__(self, hidden1=512, hidden2=256):
        super().__init__()
        self.classifier = nn.Sequential(
            nn.Flatten(),
            nn.Linear(3 * 32 * 32, hidden1),
            nn.ReLU(),
            nn.Linear(hidden1, hidden2),
            nn.ReLU(),
            nn.Linear(hidden2, 10),
        )

    def forward(self, images):
        return self.classifier(images)
