"""Synthetic release guard regressions. No official CIFAR-10 is accessed."""
import pytest
import src.heldout_baseline as evaluation
from src.heldout_baseline import verify_release, digest_json, SEEDS


@pytest.fixture
def release_case(monkeypatch):
    # All identities are synthetic and scoped to this test; never a real release.
    summary = {"run_id": "baseline-a"}
    manifest = {"seeds": SEEDS, "checkpoints": ["synthetic selection"]}
    baselines = {"baseline-a": digest_json(manifest),
                 "baseline-b": digest_json({"baseline": "b"})}
    monkeypatch.setattr(evaluation, "BASELINE_SELECTIONS", baselines)
    e3 = {c: {"run_id": c.lower() + "-run", "selection_sha256": digest_json({"condition": c})}
          for c in ("E3-DROPOUT", "E3-AUG")}
    approved = {**baselines, **{v["run_id"]: v["selection_sha256"] for v in e3.values()}}
    release = {"status": "RELEASED", "approved_by": ["Juraiz", "Shamha", "Amandi"],
               "decision_reference": "docs/decisions/example-record.md",
               "condition_config_reference": "docs/conditions/example-record.md",
               "all_condition_choices_frozen": True, "approved_runs": approved,
               "regularisation_selections": e3}
    return summary, manifest, release


def test_release_rejects_missing_approval():
    with pytest.raises(ValueError):
        verify_release(None, {"run_id": "run"}, {"seeds": SEEDS})


def test_release_requires_all_condition_choices_and_exact_manifest(release_case):
    summary, manifest, release = release_case
    verify_release(release, summary, manifest)
    approved = release["approved_runs"]
    e3 = release["regularisation_selections"]
    # A combined E3 run may bind both independently verified conditions.
    combined_digest = digest_json({"combined": True})
    combined = {c: {"run_id": "combined-e3", "selection_sha256": combined_digest} for c in e3}
    verify_release({**release, "regularisation_selections": combined,
                    "approved_runs": {**evaluation.BASELINE_SELECTIONS, "combined-e3": combined_digest}},
                   summary, manifest)
    for change in (
        {"status": "NOT_RELEASED"}, {"all_condition_choices_frozen": False},
        {"approved_by": ["Juraiz"]}, {"approved_by": "Juraiz"},
        {"approved_by": ["Juraiz", "Shamha", "Amandi", "Amandi"]},
        {"decision_reference": " "}, {"decision_reference": "TODO"},
        {"condition_config_reference": "<reference>"},
        {"approved_runs": {summary["run_id"]: digest_json(manifest)}},
        {"approved_runs": {**approved, "baseline-b": "0" * 64}},
        {"approved_runs": {**approved, "extra": digest_json("extra")}},
        {"approved_runs": []}, {"regularisation_selections": {}},
        {"regularisation_selections": {"E3-DROPOUT": e3["E3-DROPOUT"]}},
        {"regularisation_selections": {**e3, "E3-AUG": {"run_id": "baseline-a", "selection_sha256": digest_json(manifest)}}},
        {"regularisation_selections": {**e3, "E3-AUG": {"run_id": "aug", "selection_sha256": "0" * 64}}},
        {"regularisation_selections": {**e3, "E3-AUG": {"run_id": e3["E3-DROPOUT"]["run_id"], "selection_sha256": digest_json("conflict")}}},
    ):
        with pytest.raises(ValueError):
            verify_release({**release, **change}, summary, manifest)
    with pytest.raises(ValueError):
        verify_release(release, summary, {**manifest, "checkpoints": ["changed"]})
    with pytest.raises(ValueError):
        verify_release(release, {"run_id": "different-run"}, manifest)


def test_verify_only_never_accesses_data(monkeypatch, tmp_path, release_case):
    import json
    summary, manifest, release = release_case
    monkeypatch.setattr(evaluation, "verify_training", lambda *args: (summary, {}, manifest, {}, []))
    def forbidden(*args, **kwargs):
        pytest.fail("Dataset access is forbidden before release or with existing output")
    monkeypatch.setattr(evaluation, "prepare_cifar10", forbidden)
    monkeypatch.setattr(evaluation, "evaluate_held_out_test", forbidden)
    run_dir = tmp_path / "original"
    run_dir.mkdir()
    output = tmp_path / "output"
    out = evaluation.evaluate_saved_baseline(run_dir, tmp_path, output, 1, verify_only=True)
    assert out["test_partition_evaluated"] is False
    assert not output.exists()
    with pytest.raises(ValueError, match="Held-out release file required"):
        evaluation.evaluate_saved_baseline(run_dir, tmp_path, output, 1)
    release_file = tmp_path / "synthetic_release.json"
    release_file.write_text(json.dumps({**release, "regularisation_selections": {}}))
    with pytest.raises(ValueError, match="both E3"):
        evaluation.evaluate_saved_baseline(run_dir, tmp_path, output, 1, release_path=release_file)
    assert not output.exists()
    release_file.write_text(json.dumps(release))
    output.mkdir()
    with pytest.raises(ValueError, match="already exists"):
        evaluation.evaluate_saved_baseline(run_dir, tmp_path, output, 1, release_path=release_file)
    with pytest.raises(ValueError, match="separate output"):
        evaluation.evaluate_saved_baseline(run_dir, tmp_path, run_dir / "inside", 1, release_path=release_file)
