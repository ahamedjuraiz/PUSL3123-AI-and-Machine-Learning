"""Cross-entropy training and validation-based checkpoint selection."""

from dataclasses import asdict, dataclass
from time import perf_counter

import torch
from torch import nn

from .evaluation import ClassificationMetrics, ClassificationTotals, evaluate_classifier
from .utils import atomic_output, count_trainable_parameters, save_json


@dataclass(frozen=True)
class EpochRecord:
    epoch: int
    train: ClassificationMetrics
    validation: ClassificationMetrics


@dataclass(frozen=True)
class TrainingRun:
    history: tuple[EpochRecord, ...]
    selected_epoch: int
    trainable_parameters: int
    training_seconds: float


def make_optimizer(model, *, name="Adam", learning_rate=0.001, **options):
    """Create an Adam, AdamW or SGD optimiser with explicit options."""
    optimizers = {"Adam": torch.optim.Adam, "AdamW": torch.optim.AdamW, "SGD": torch.optim.SGD}
    if name not in optimizers:
        raise ValueError(f"Unknown optimiser {name!r}. Choose from {', '.join(optimizers)}")
    parameters = (parameter for parameter in model.parameters() if parameter.requires_grad)
    return optimizers[name](parameters, lr=learning_rate, **options)


@torch.enable_grad()
def train_one_epoch(model, loader, optimizer, device):
    """Update parameters and return sample-weighted metrics for one epoch."""
    model.train()
    criterion = nn.CrossEntropyLoss()
    totals = ClassificationTotals()
    for inputs, targets in loader:
        inputs, targets = inputs.to(device), targets.to(device)
        optimizer.zero_grad(set_to_none=True)
        logits = model(inputs)
        loss = criterion(logits, targets)
        if not torch.isfinite(loss).item():
            raise FloatingPointError("Non-finite training loss; optimisation stopped")
        loss.backward()
        optimizer.step()
        totals.add(loss, logits, targets)
    return totals.metrics()


def validate_one_epoch(model, loader, device):
    """Report validation loss and accuracy without parameter updates."""
    return evaluate_classifier(model, loader, device)


def save_checkpoint(path, model, optimizer, *, epoch, validation, metadata=None):
    """Save model and optimiser state plus validation metrics and run metadata."""
    checkpoint = {
        "model": model.state_dict(),
        "optimizer": optimizer.state_dict(),
        "epoch": epoch,
        "validation": asdict(validation),
        "metadata": {} if metadata is None else metadata,
    }
    with atomic_output(path) as temporary:
        torch.save(checkpoint, temporary)


def load_checkpoint(path, model, *, optimizer=None, map_location="cpu"):
    """Restore model state and optionally optimiser state. Return checkpoint metadata."""
    checkpoint = torch.load(path, map_location=map_location, weights_only=True)
    model.load_state_dict(checkpoint["model"])
    if optimizer is not None:
        optimizer.load_state_dict(checkpoint["optimizer"])
    return {key: checkpoint[key] for key in ("epoch", "validation", "metadata")}


def fit(model, train_loader, validation_loader, optimizer, device, *, epochs,
        checkpoint_path, history_path=None, metadata=None):
    """Train for a positive epoch budget and save the earliest best validation model.

    Model and optimiser must already use the target device. The in-memory model
    retains the last epoch weights. Reload the checkpoint for selected-model metrics.
    """
    if type(epochs) is not int or epochs <= 0:
        raise ValueError("Choose a positive integer epoch budget before training")

    history = []
    best_accuracy = -1.0
    selected_epoch = 0
    start = perf_counter()
    for epoch in range(1, epochs + 1):
        train = train_one_epoch(model, train_loader, optimizer, device)
        validation = validate_one_epoch(model, validation_loader, device)
        history.append(EpochRecord(epoch, train, validation))
        if validation.accuracy > best_accuracy:
            save_checkpoint(checkpoint_path, model, optimizer, epoch=epoch,
                            validation=validation, metadata=metadata)
            best_accuracy = validation.accuracy
            selected_epoch = epoch

    run = TrainingRun(tuple(history), selected_epoch, count_trainable_parameters(model),
                      perf_counter() - start)
    if history_path is not None:
        save_json(history_path, {**asdict(run), "metadata": {} if metadata is None else metadata})
    return run
