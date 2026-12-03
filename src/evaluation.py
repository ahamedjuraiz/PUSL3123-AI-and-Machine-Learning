"""Sample-weighted classification metrics and explicit evaluation entry points."""

from dataclasses import dataclass
import math

import torch
from torch import nn
from torchvision import datasets

from .dataset import make_loader, make_transforms


@dataclass(frozen=True)
class ClassificationMetrics:
    """Mean cross-entropy, accuracy as a fraction and number of examples."""

    loss: float
    accuracy: float
    samples: int


class ClassificationTotals:
    def __init__(self):
        self.loss_sum = 0.0
        self.correct = 0
        self.samples = 0

    @torch.no_grad()
    def add(self, loss, logits, targets):
        value = loss.item()
        if not math.isfinite(value):
            raise FloatingPointError("Non-finite classification loss; evaluation stopped")
        self.loss_sum += value * targets.numel()
        self.correct += (logits.argmax(dim=1) == targets).sum().item()
        self.samples += targets.numel()

    def metrics(self):
        if not self.samples:
            raise ValueError("Cannot calculate classification metrics for an empty loader")
        return ClassificationMetrics(self.loss_sum / self.samples,
                                     self.correct / self.samples, self.samples)


@torch.inference_mode()
def evaluate_classifier(model, loader, device):
    """Evaluate raw logits against integer labels with gradients disabled."""
    model.eval()
    criterion = nn.CrossEntropyLoss()
    totals = ClassificationTotals()
    for inputs, targets in loader:
        inputs, targets = inputs.to(device), targets.to(device)
        logits = model(inputs)
        totals.add(criterion(logits, targets), logits, targets)
    return totals.metrics()


def evaluate_validation(model, data, device, **loader_options):
    """Evaluate the deterministic validation view of the training partition."""
    return evaluate_classifier(model, make_loader(data.validation, **loader_options), device)


def evaluate_clean_training(model, data, device, **loader_options):
    """Evaluate the training indices with deterministic evaluation transforms."""
    return evaluate_classifier(model, make_loader(data.clean_train, **loader_options), device)


def evaluate_held_out_test(model, root, data, device, *, download=False, **loader_options):
    """Evaluate a frozen model on the official test partition as a separate step."""
    _, transform = make_transforms(data.mean, data.std)
    test = datasets.CIFAR10(root, train=False, transform=transform, download=download)
    return evaluate_classifier(model, make_loader(test, **loader_options), device)


def generalisation_gap_pp(clean_train, held_out_test):
    """Return clean training accuracy minus test accuracy in percentage points."""
    return 100 * (clean_train.accuracy - held_out_test.accuracy)


def experiment_metrics(run, *, clean_train=None, held_out_test=None):
    """Return metric columns for experiment_results.csv, with accuracies in percent."""
    selected = run.history[run.selected_epoch - 1]
    return {
        "selected_epoch": run.selected_epoch,
        "train_loss": selected.train.loss,
        "validation_loss": selected.validation.loss,
        "validation_accuracy": 100 * selected.validation.accuracy,
        "clean_train_accuracy": None if clean_train is None else 100 * clean_train.accuracy,
        "test_accuracy": None if held_out_test is None else 100 * held_out_test.accuracy,
        "generalisation_gap_pp": (
            None if clean_train is None or held_out_test is None
            else generalisation_gap_pp(clean_train, held_out_test)
        ),
        "trainable_parameters": run.trainable_parameters,
        "training_seconds": run.training_seconds,
    }
