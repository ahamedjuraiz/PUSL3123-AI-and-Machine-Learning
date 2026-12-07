
"""Dropout CNN for Exercise 3 regularisation experiments."""

from torch import nn

from src.models.cnn import BaselineCNN


class DropoutCNN(BaselineCNN):
    """Baseline CNN with dropout before the linear classifier."""

    def __init__(self):
        super().__init__(channels=(32, 64))

        # Frozen E3-DROPOUT probability.
        self.dropout = nn.Dropout(p=0.5)

    def forward(self, images):
        features = self.features(images)
        features = features.flatten(start_dim=1)

        # Dropout is active during training and disabled in evaluation.
        features = self.dropout(features)

        return self.classifier(features)
