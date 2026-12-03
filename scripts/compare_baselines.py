"""Recompute matched E1/E2 development comparison, never evaluate test data."""
import csv
import math
from pathlib import Path
from statistics import mean, stdev

ROOT = Path(__file__).resolve().parents[1]
RUNS = {"MLP": "E1_MLP/20261203T191855404613Z", "CNN": "E2_CNN/20261203T192959262391Z"}
SEEDS = (42, 123, 2026)
EPOCH_METRICS = ("training_loss", "validation_loss", "training_accuracy_pct", "validation_accuracy_pct")
SELECTED_METRICS = ("clean_train_accuracy", "validation_accuracy", "training_seconds", "train_loss", "validation_loss")

def read_rows(path):
    with path.open(newline="", encoding="utf-8") as stream:
        return list(csv.DictReader(stream))

def write_rows(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

def stats(row, key, values):
    values = list(values)
    if len(values) != 3 or not all(math.isfinite(v) for v in values):
        raise ValueError(f"Invalid values for {key}")
    row[key + "_mean"], row[key + "_sd"] = mean(values), stdev(values)

def compare():
    curves, summary = [], []
    for model, run in RUNS.items():
        folder = ROOT / "results/training" / run
        epochs = read_rows(folder / "epoch_metrics.csv")
        selected = read_rows(folder / "selected_metrics.csv")
        if len(epochs) != 30 or len(selected) != 3 or any(r["test_accuracy"] for r in selected):
            raise ValueError("Unexpected training-only input")
        for seed in SEEDS:
            history = [r for r in epochs if int(r["seed"]) == seed]
            chosen = [r for r in selected if int(r["seed"]) == seed]
            if len(chosen) != 1 or [int(r["epoch"]) for r in history] != list(range(1, 11)):
                raise ValueError("Incomplete seed history")
            best = max(history, key=lambda r: float(r["validation_accuracy_pct"]))
            if int(chosen[0]["selected_epoch"]) != int(best["epoch"]):
                raise ValueError("Selection rule mismatch")
            if not math.isclose(float(chosen[0]["validation_accuracy"]), float(best["validation_accuracy_pct"]), abs_tol=1e-9):
                raise ValueError("Selected accuracy mismatch")
        for epoch in range(1, 11):
            rows = [r for r in epochs if int(r["epoch"]) == epoch]
            row = {"model": model, "epoch": epoch, "n": 3}
            for key in EPOCH_METRICS:
                stats(row, key, (float(r[key]) for r in rows))
            curves.append(row)
        parameters = {int(r["trainable_parameters"]) for r in selected}
        if len(parameters) != 1:
            raise ValueError("Parameter count differs across seeds")
        row = {"model": model, "n": 3, "parameters": parameters.pop()}
        for key in SELECTED_METRICS:
            stats(row, key, (float(r[key]) for r in selected))
        stats(row, "train_validation_gap", (float(r["clean_train_accuracy"])-float(r["validation_accuracy"]) for r in selected))
        summary.append(row)
    return curves, summary

def main():
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    curves, summary = compare()
    out = ROOT / "results/comparison/E1_E2"
    out.mkdir(parents=True, exist_ok=True)
    write_rows(out / "epoch_comparison.csv", curves)
    write_rows(out / "selected_comparison.csv", summary)
    for metric, ylabel in (("loss", "Cross-entropy loss"), ("accuracy_pct", "Accuracy (%)")):
        fig, ax = plt.subplots(figsize=(8.5, 4.45), layout="constrained")
        for model, colour in (("MLP", "#355C9A"), ("CNN", "#B85C18")):
            rows = [r for r in curves if r["model"] == model]
            for split, style in (("training", "-"), ("validation", "--")):
                key = split + "_" + metric
                x = [r["epoch"] for r in rows]
                y = [r[key+"_mean"] for r in rows]
                sd = [r[key+"_sd"] for r in rows]
                ax.plot(x, y, style, color=colour, label=f"{model} {split}")
                ax.fill_between(x, [a-b for a,b in zip(y,sd)], [a+b for a,b in zip(y,sd)], color=colour, alpha=.10)
        ax.set(xlabel="Epoch", ylabel=ylabel, xticks=list(range(1,11)), ylim=(0,2 if metric=="loss" else 100))
        ax.set_title("Matched MLP and CNN — mean ± sample SD (n=3)")
        ax.grid(alpha=.2)
        ax.legend(ncol=2)
        name = "matched_loss" if metric=="loss" else "matched_accuracy"
        fig.savefig(out / (name+".svg"))
        fig.savefig(out / (name+".png"), dpi=300)
        plt.close(fig)
    print("Development comparison complete; no test evaluation.")

if __name__ == "__main__":
    main()
