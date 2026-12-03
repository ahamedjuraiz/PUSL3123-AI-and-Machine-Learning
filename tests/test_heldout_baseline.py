"""Synthetic tests for the release guard; no official CIFAR-10 access."""
import pytest
from src.heldout_baseline import verify_release, digest_json, SEEDS


def test_release_rejects_missing_approval():
    with pytest.raises(ValueError):
        verify_release(None, {"run_id": "run"}, {"seeds": SEEDS})


def test_release_requires_all_condition_choices_and_exact_manifest():
    summary = {"run_id": "run"}
    manifest = {"seeds": SEEDS, "checkpoints": []}
    release = {"status": "RELEASED", "approved_by": ["Juraiz", "Shamha", "Amandi"],
               "decision_reference": "synthetic test fixture", "condition_config_reference": "synthetic fixture",
               "all_condition_choices_frozen": True, "approved_runs": {"run": digest_json(manifest)}}
    verify_release(release, summary, manifest)
    with pytest.raises(ValueError):
        verify_release({**release, "all_condition_choices_frozen": False}, summary, manifest)
    with pytest.raises(ValueError):
        verify_release({**release, "approved_by": ["Juraiz"]}, summary, manifest)
    with pytest.raises(ValueError):
        verify_release(release, summary, {**manifest, "checkpoints": ["changed"]})
