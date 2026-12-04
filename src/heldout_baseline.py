"""Evaluate selected baseline checkpoints without fitting or selecting again.

The release is a separate, explicit group decision, not an automatic consequence
of a frozen baseline. Run directories and original training evidence are read-only.
"""
import argparse
import csv
import hashlib
import json
import importlib.metadata
import statistics
import sys
from pathlib import Path

import torch

from .dataset import prepare_cifar10, make_loader
from .evaluation import evaluate_classifier, evaluate_held_out_test
from .mlp import CIFAR10MLP
from .models.cnn import BaselineCNN
from .training import load_checkpoint
from .utils import count_trainable_parameters, select_device, save_json

SEEDS = [42, 123, 2026]
SPLIT_ID = "6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f"
MEMBERS = {"Juraiz", "Shamha", "Amandi"}
SOURCE = "e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7"


def require(condition, message):
    if not condition:
        raise ValueError(message)


def read_json(path):
    return Path(path).read_text(encoding="utf-8")


def load_json(path):
    return json.loads(read_json(path))


def digest_json(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True, separators=(",", ":")).encode()).hexdigest()


def digest_file(path):
    h = hashlib.sha256()
    with Path(path).open("rb") as f:
        for block in iter(lambda: f.read(1024 * 1024), b""):
            h.update(block)
    return h.hexdigest()


def verify_training(run_dir, exercise, approval_path=None):
    """Verify the original run, selection rule and saved bytes; load no dataset."""
    run_dir = Path(run_dir)
    summary = load_json(run_dir / "run_summary.json")
    config = load_json(run_dir / "configuration.json")
    selection = load_json(run_dir / "selection_manifest.json")
    require(summary["status"] == "training_complete_test_pending", "Not a completed training-only run")
    require(summary["test_partition_evaluated"] is False, "Unexpected test status")
    require(summary["run_id"] == run_dir.name, "Run ID mismatch")
    require(summary["mode"] == config["mode"] == selection["mode"] == "train", "Not training-only evidence")
    require(summary["source_commit"] == config["source_commit"] == selection["source_commit"] == SOURCE, "Unexpected source")
    require(summary["split_id"] == selection["split_id"] == SPLIT_ID, "Unexpected split")
    require(summary["seeds"] == config["seeds"] == selection["seeds"] == SEEDS, "Seed mismatch")
    require(summary["epochs"] == config["epochs"] == 10, "Budget mismatch")
    common = config["common"]
    require(common["dataset"] == {"train_size": 45000, "validation_size": 5000, "split_seed": 42, "augmentation": False}, "Dataset settings changed")
    require(common["loader"] == {"batch_size": 128, "num_workers": 0}, "Loader settings changed")
    training = common["training"]
    require(training["epochs"] == 10 and training["run_seeds"] == SEEDS and training["deterministic"] is True, "Training settings changed")
    require(training["optimizer"] == {"name": "Adam", "learning_rate": 0.001, "weight_decay": 0.0}, "Optimiser changed")
    approval = load_json(approval_path) if approval_path else config.get("approval")
    if approval is None and (run_dir / "approval.json").exists():
        approval = load_json(run_dir / "approval.json")
    require(isinstance(approval, dict), "Supply the original approval object")
    require(approval["status"] == "FROZEN" and set(approval["approved_by"]) == MEMBERS, "Approval record incomplete")
    require(approval["common"] == common and approval["source_commit"] == SOURCE and approval["split_id"] == SPLIT_ID, "Approval mismatch")
    require(digest_json(approval) == summary["approval_sha256"] == config["approval_sha256"] == selection["approval_sha256"], "Approval hash mismatch")
    require(approval["held_out_evaluation_approved"] is False, "Training approval must not itself release test data")
    require(exercise in (1, 2), "Only baseline exercises supported")
    model_key = "mlp" if exercise == 1 else "cnn"
    require(config["model"] == approval[model_key], "Model configuration mismatch")
    expected = {"hidden1": 512, "hidden2": 256} if exercise == 1 else {"channels": [32, 64]}
    require(config["model"] == expected, "Unexpected baseline architecture")
    checkpoints = selection["checkpoints"]
    require([x["seed"] for x in checkpoints] == SEEDS, "Incomplete checkpoint selection")
    require([x["selected_epoch"] for x in checkpoints] == summary["selected_epochs"], "Selected epochs mismatch")
    prep = load_json(run_dir / "preprocessing.json")
    require(prep["split_id"] == SPLIT_ID and prep["train_size"] == 45000 and prep["validation_size"] == 5000, "Preprocessing mismatch")
    split = load_json(run_dir / "cifar10_split.json")
    require(digest_json([split["train_indices"], split["validation_indices"]]) == SPLIT_ID, "Split file mismatch")
    require(len(prep["mean"]) == len(prep["std"]) == 3 and all(s > 0 for s in prep["std"]), "Invalid preprocessing statistics")
    records = []
    for entry in checkpoints:
        seed = entry["seed"]
        folder = run_dir / f"seed_{seed}"
        checkpoint = folder / "best.pt"
        require(digest_file(checkpoint) == entry["sha256"], f"Checkpoint hash mismatch for {seed}")
        history = load_json(folder / "history.json")
        metrics = load_json(folder / "development_metrics.json")
        rows = history["history"]
        require([row["epoch"] for row in rows] == list(range(1, 11)), f"Incomplete epoch history for {seed}")
        best = max(rows, key=lambda row: row["validation"]["accuracy"])
        require(best["epoch"] == entry["selected_epoch"] == history["selected_epoch"] == metrics["selected_epoch"], f"Selection rule mismatch for {seed}")
        require(history["metadata"]["seed"] == seed and history["metadata"]["approval_sha256"] == digest_json(approval), f"History metadata mismatch for {seed}")
        require(metrics["test_partition_evaluated"] is False and metrics["test_accuracy"] is None and metrics["generalisation_gap_pp"] is None, f"Unexpected test metrics for {seed}")
        require(metrics["checkpoint_sha256"] == entry["sha256"], f"Metrics hash mismatch for {seed}")
        require(abs(metrics["validation_accuracy"] - 100 * best["validation"]["accuracy"]) < 1e-8, f"Validation accuracy mismatch for {seed}")
        records.append((entry, checkpoint, history, metrics))
    return summary, config, selection, prep, records


# Original baseline selections are immutable; E3 selections are recorded after
# its development work is verified. A combined E3 manifest may cover both conditions.
BASELINE_SELECTIONS = {
    "20261203T191855404613Z": "7f46804645b74de5970e4fb4254e6c705dbbafc09417f0dfd5fac31aa6cb9f82",
    "20261203T192959262391Z": "639f4d398bc859c8609351d238e6338473a03b6d60ff8e38bb3ee3fa149e8af6",
}
REGULARISATION_CONDITIONS = {"E3-DROPOUT", "E3-AUG"}


def _reference(value):
    """Reject empty or obvious template references, not authenticate a decision."""
    placeholders = {"todo", "tbd", "pending", "placeholder", "n/a", "none", "test",
                    "synthetic fixture", "synthetic test fixture", "unknown"}
    return (isinstance(value, str) and bool(value.strip())
            and value.strip().casefold() not in placeholders
            and not any(mark in value for mark in ("<", ">", "[", "]")))


def _sha256(value):
    return (isinstance(value, str) and len(value) == 64
            and all(ch in "0123456789abcdef" for ch in value)
            and len(set(value)) > 1)


def verify_release(release, summary, selection):
    """Require one release binding both original baselines and both E3 conditions.

    This validates record structure and exact baseline digests, not the authenticity
    of member approval or E3 artefact bytes. The group must independently verify
    the E3 manifests and decision references before issuing the real release.
    """
    require(isinstance(release, dict), "Held-out release required")
    members = release.get("approved_by")
    require(release.get("status") == "RELEASED" and isinstance(members, list)
            and len(members) == len(MEMBERS) and all(isinstance(x, str) for x in members)
            and set(members) == MEMBERS, "Held-out release not approved by all members")
    require(_reference(release.get("decision_reference"))
            and _reference(release.get("condition_config_reference")),
            "Actual decision/configuration references required")
    require(release.get("all_condition_choices_frozen") is True, "E3/E4 condition choices not frozen")
    approved = release.get("approved_runs")
    require(isinstance(approved, dict), "Approved run mapping required")
    require(all(approved.get(run) == digest for run, digest in BASELINE_SELECTIONS.items()),
            "Release must bind both original baseline selections")
    regularisation = release.get("regularisation_selections")
    require(isinstance(regularisation, dict) and set(regularisation) == REGULARISATION_CONDITIONS,
            "Release must bind both E3 regularisation selections")
    expected = dict(BASELINE_SELECTIONS)
    for condition in sorted(REGULARISATION_CONDITIONS):
        entry = regularisation[condition]
        require(isinstance(entry, dict) and set(entry) == {"run_id", "selection_sha256"},
                f"Invalid selection record for {condition}")
        run_id, digest = entry["run_id"], entry["selection_sha256"]
        require(_reference(run_id) and run_id == run_id.strip() and run_id not in BASELINE_SELECTIONS
                and _sha256(digest), f"Invalid E3 selection identity for {condition}")
        require(run_id not in expected or expected[run_id] == digest,
                "Conflicting digests for a shared E3 run")
        expected[run_id] = digest
    require(approved == expected, "Approved runs must match the exact release inventory")
    require(summary.get("run_id") in BASELINE_SELECTIONS
            and BASELINE_SELECTIONS[summary["run_id"]] == digest_json(selection),
            "Release does not bind this exact original baseline selection manifest")

def evaluate_saved_baseline(run_dir, data_root, output_dir, exercise, *, release_path=None, approval_path=None, device="auto", download=False, verify_only=False):
    """Verify first; optionally evaluate the official test set after release."""
    run_dir, output_dir = Path(run_dir), Path(output_dir)
    summary, config, selection, prep, records = verify_training(run_dir, exercise, approval_path)
    if verify_only:
        return {"run_id": summary["run_id"], "selection_sha256": digest_json(selection), "verified_seeds": SEEDS, "test_partition_evaluated": False}
    require(release_path is not None, "Held-out release file required")
    release = load_json(release_path)
    verify_release(release, summary, selection)
    require(output_dir.resolve() != run_dir.resolve() and run_dir.resolve() not in output_dir.resolve().parents
            and output_dir.resolve() not in run_dir.resolve().parents, "Use a separate output directory")
    require(not output_dir.exists(), "Evaluation output already exists; preserve and investigate")
    device = select_device(device)
    # All file hashes and approval checks precede access to any official data.
    dataset_options = dict(config["common"]["dataset"])
    require(dataset_options.pop("augmentation") is False, "Baseline augmentation must be disabled")
    data = prepare_cifar10(data_root, run_dir / "cifar10_split.json", download=download, **dataset_options)
    require(data.split.split_id == SPLIT_ID, "Development split mismatch")
    require(all(abs(a-b) < 1e-7 for a,b in zip(data.mean, prep["mean"])) and all(abs(a-b) < 1e-7 for a,b in zip(data.std, prep["std"])), "Training-only normalisation mismatch")
    factory = CIFAR10MLP if exercise == 1 else BaselineCNN
    models = []
    for entry, checkpoint, history, metrics in records:
        model = factory(**config["model"]).to(device)
        details = load_checkpoint(checkpoint, model, map_location=device)
        require(details["epoch"] == entry["selected_epoch"], "Checkpoint epoch mismatch")
        require(details["metadata"] == history["metadata"], "Checkpoint metadata mismatch")
        require(count_trainable_parameters(model) == metrics["trainable_parameters"], "Parameter count mismatch")
        val = evaluate_classifier(model, make_loader(data.validation, seed=entry["seed"], **config["common"]["loader"]), device)
        require(val.samples == 5000 and abs(100 * val.accuracy - metrics["validation_accuracy"]) < 1e-8, "Reloaded validation accuracy differs; investigate without opening test set")
        models.append(model)
    # No test data are opened until *all* selected checkpoints have been reloaded and checked.
    output_dir.mkdir(parents=True, exist_ok=False)
    save_json(output_dir / "release.json", release)
    save_json(output_dir / "environment.json", {"python": sys.version, "packages": {name: importlib.metadata.version(name) for name in ("torch", "torchvision", "numpy", "PyYAML")}, "device": str(device), "cuda_version": torch.version.cuda, "gpu": torch.cuda.get_device_name(0) if device.type == "cuda" else None})
    save_json(output_dir / "held_out_started.json", {"run_id": summary["run_id"], "selection_sha256": digest_json(selection)})
    results = []
    for model, (entry, checkpoint, history, metrics) in zip(models, records):
        test = evaluate_held_out_test(model, data_root, data, device, download=False, seed=entry["seed"], **config["common"]["loader"])
        require(test.samples == 10000, "Incomplete test partition")
        row = {k: v for k,v in metrics.items() if k not in ("checkpoint_sha256", "test_partition_evaluated")}
        row.update(seed=entry["seed"], test_accuracy=100 * test.accuracy, test_loss=test.loss,
                   generalisation_gap_pp=metrics["clean_train_accuracy"] - 100 * test.accuracy)
        results.append(row)
        save_json(output_dir / f"seed_{entry['seed']}_test.json", row)
    with (output_dir / "selected_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(results[0]))
        writer.writeheader()
        writer.writerows(results)
    aggregate = []
    for metric in ("clean_train_accuracy", "validation_accuracy", "test_accuracy", "generalisation_gap_pp", "train_loss", "validation_loss", "test_loss", "trainable_parameters", "training_seconds"):
        values = [row[metric] for row in results]
        aggregate.append({"metric": metric, "n": len(values), "mean": statistics.mean(values), "sample_sd": statistics.stdev(values)})
    with (output_dir / "aggregate_metrics.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=list(aggregate[0]))
        writer.writeheader()
        writer.writerows(aggregate)
    with (Path(__file__).resolve().parents[1] / "experiment_results.csv").open(encoding="utf-8") as f:
        fields = next(csv.reader(f))
    with (output_dir / f"experiment_results_e{exercise}.csv").open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        for row, (entry, checkpoint, history, metrics) in zip(results, records):
            writer.writerow({**row, "experiment_id": f"E{exercise}-{summary['run_id']}-s{entry['seed']}", "exercise": exercise, "owner": "Juraiz" if exercise == 1 else "Shamha", "condition": "baseline_mlp" if exercise == 1 else "baseline_cnn", "config_path": str(run_dir / "configuration.json"), "commit_sha": SOURCE, "split_id": SPLIT_ID, "status": "Complete", "history_path": str(checkpoint.parent / "history.json"), "checkpoint_path": str(checkpoint), "environment_path": str(run_dir / "environment.json"), "notes": f"Evaluation-only release {digest_json(release)}; evaluation environment {output_dir / 'environment.json'}"})
    save_json(output_dir / "held_out_complete.json", {"run_id": summary["run_id"], "selection_sha256": digest_json(selection), "seeds": SEEDS, "samples_per_seed": 10000, "test_partition_evaluated": True})
    return results


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--run-dir", required=True)
    parser.add_argument("--data-root", required=True)
    parser.add_argument("--output-dir", required=True)
    parser.add_argument("--exercise", type=int, choices=[1, 2], required=True)
    parser.add_argument("--approval")
    parser.add_argument("--release")
    parser.add_argument("--device", default="auto")
    parser.add_argument("--download", action="store_true")
    parser.add_argument("--verify-only", action="store_true")
    args = parser.parse_args()
    print(json.dumps(evaluate_saved_baseline(args.run_dir, args.data_root, args.output_dir, args.exercise,
        release_path=args.release, approval_path=args.approval, device=args.device, download=args.download,
        verify_only=args.verify_only), indent=2))
