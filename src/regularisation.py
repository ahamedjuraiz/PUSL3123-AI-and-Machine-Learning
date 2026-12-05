
"""Frozen augmentation conditions for Exercise 3."""

from torchvision import transforms


def build_augmentation(condition_id):
    """Return the training-only augmentation for an E3 condition."""

    if condition_id in ("E3-BASE", "E3-DROPOUT"):
        return None

    if condition_id == "E3-AUG":
        return transforms.Compose([
            transforms.RandomCrop(
                size=32,
                padding=4,
                padding_mode="constant",
                fill=0,
            ),
            transforms.RandomHorizontalFlip(p=0.5),
        ])

    raise ValueError(
        f"Unknown Exercise 3 condition: {condition_id}"
    )
