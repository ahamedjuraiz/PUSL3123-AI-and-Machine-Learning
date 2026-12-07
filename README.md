# PUSL3123 ML Coursework

The shared framework prepares CIFAR-10 development data, trains a supplied
PyTorch classifier and records validation-selected checkpoints. The settings in
`configs/baseline.yaml` follow the frozen common baseline [experimental protocol](EXPERIMENT_PROTOCOL.md). E3/E4 condition-specific configurations and the held-out release remain separate. Do not change the approved training budget without group agreement.

## Setup and tests

The original development requirements and observed GPU environment are historical records. Use the candidate common CPU setup below for portable notebook checks; exact installed versions have passed local regression execution, but final clean installation and extracted ZIP remain pending. For a candidate fresh CPU installation use the isolated [clean-install preflight](validation/ML-009_Clean_Install_Preflight.ipynb); its isolated installation passed at command-exit level; the logging-enhanced revision and final ZIP verification remain to be executed. The recorded GPU package versions are in `requirements-colab-observed.txt`. See [observed environments and clean reproduction gates](docs/REPRODUCTION_ENVIRONMENT.md). Test installation before the submission freeze. Use a Python version supported by the chosen package pair. For CUDA, install the matching PyTorch and torchvision
builds for your CUDA platform using the official PyTorch wheel index, then install
the remaining requirements.

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.10.0+cpu torchvision==0.25.0+cpu
python -m pip install -r requirements-e2-portable-cpu.txt
python -m pip check
python -m pytest -q
```

The automated tests use synthetic data and temporary files. Keep downloaded data,
checkpoints and per-run histories outside the checkout. In Google Colab, use a writable data and run directory outside the repository checkout.

## Examiner-facing candidates and historical evidence

Use `notebooks/Exercise_1_MLP_Submission.ipynb`, `notebooks/Exercise_2_CNN_Portable.ipynb`, `notebooks/Exercise_3_Regularisation.ipynb` and `notebooks/Exercise_4_Width_and_Depth.ipynb`. Default results reproduction and synthetic preflight use fresh kernels without private Drive or test data. Historical training, pilot and evaluation-only notebooks are retained as evidence; do not execute their older `final`/evaluation pathways or package them as submission notebooks. Use the updated portable baseline evaluators only after the documented group release. See `docs/SUBMISSION_CLOSURE_CHECKLIST.md` and `docs/HELD_OUT_EVALUATION_PLAN.md`.

## Integrate a model

Supply a callable that takes the options under `model` and returns an
`nn.Module`. For CIFAR-10 it receives float image batches shaped
`[batch, 3, 32, 32]` and returns raw class logits shaped `[batch, 10]`.
Targets are integer class indices. Cross-entropy computes log-softmax internally.

Call the function below from the repository root or a notebook whose working
directory is the repository root. Pass a chosen pilot budget as `epochs` or set
`training.epochs` in the configuration. Use a separate `run_dir` for each
run and reuse the same `split_path` across conditions with the matching split
configuration. To reproduce a model run, seed before building the model and
loaders, and repeat on the same software and hardware.

```python
from pathlib import Path

from src.dataset import make_loader, prepare_cifar10
from src.evaluation import evaluate_clean_training, experiment_metrics
from src.training import fit, load_checkpoint, make_optimizer
from src.utils import load_config, seed_everything, select_device


def run_development(model_factory, data_root, split_path, run_dir, *,
                    epochs=None, seed=None, download=False, augmentation=None):
    config = load_config("configs/baseline.yaml")
    training = config["training"]
    epochs = training["epochs"] if epochs is None else epochs
    if type(epochs) is not int or epochs <= 0:
        raise ValueError("Set a positive pilot epoch budget")
    seed = training["run_seeds"][0] if seed is None else seed
    seed_everything(seed, deterministic=training["deterministic"])
    device = select_device(training["device"])

    dataset_options = config["dataset"].copy()
    use_augmentation = dataset_options.pop("augmentation")
    if use_augmentation and augmentation is None:
        raise ValueError("Supply an augmentation callable")
    data = prepare_cifar10(data_root, split_path, download=download,
                           augmentation=augmentation if use_augmentation else None,
                           **dataset_options)
    loader_options = {**config["loader"], "seed": seed}
    train = make_loader(data.train, shuffle=True, **loader_options)
    validation = make_loader(data.validation, **loader_options)

    model = model_factory(**config["model"]).to(device)
    optimizer = make_optimizer(model, **training["optimizer"])
    run_dir = Path(run_dir)
    checkpoint_path = run_dir / "best.pt"
    history_path = run_dir / "history.json"
    metadata = {"seed": seed, "split_id": data.split.split_id,
                "mean": list(data.mean), "std": list(data.std),
                "config": config, "epochs": epochs, "device": str(device)}
    run = fit(model, train, validation, optimizer, device, epochs=epochs,
              checkpoint_path=checkpoint_path, history_path=history_path, metadata=metadata)

    load_checkpoint(checkpoint_path, model, map_location=device)
    clean_train = evaluate_clean_training(model, data, device, **loader_options)
    metrics = experiment_metrics(run, clean_train=clean_train)
    row_fields = {**metrics, "split_id": data.split.split_id, "seed": seed,
                  "history_path": str(history_path), "checkpoint_path": str(checkpoint_path)}
    return model, data, run, row_fields
```

For a first run with no local data, pass `download=True`. Torchvision's checked
archive contains both official partitions. The development loader checks and
reads the training batches and metadata. Persisted split indices and
their SHA-256 ID identify the exact train/validation partition. Normalisation
uses pixels from the training subset. For a configured augmentation condition,
pass a callable that accepts and returns a PIL image.

## Public interfaces

| API | Contract |
| --- | --- |
| `utils.load_config(path)` | Loads a YAML mapping. |
| `utils.seed_everything(seed, deterministic=True)`, `select_device(device="auto")` | Seed Python, NumPy and PyTorch, and resolve the device. Strict deterministic mode can raise for unsupported operations. |
| `dataset.make_split(size, ...)`, `load_or_create_split(path, size, ...)` | Return ordered training and validation indices with a stable `split_id`. The persisted variant verifies exact coverage, sizes, seed and identifier on reuse. |
| `dataset.prepare_cifar10(root, split_path, ...)` | Returns `train`, `validation` and `clean_train` datasets with their split and fitted channel `mean` and `std`. |
| `dataset.channel_statistics(subset)`, `make_transforms(mean, std, augmentation=None)` | Fit pixel-weighted statistics from a tensor dataset and build training and deterministic evaluation transforms. |
| `dataset.make_loader(dataset, ...)` | Returns a seeded PyTorch loader that retains the final partial batch. |
| `training.make_optimizer(model, ...)` | Configures Adam, AdamW or SGD. Call after moving the model to its device. |
| `training.train_one_epoch(model, loader, optimizer, device)`, `validate_one_epoch(model, loader, device)` | Return sample-weighted mean cross-entropy, accuracy as a fraction, and sample count. |
| `training.fit(model, train_loader, validation_loader, optimizer, device, ...)` | Returns a `TrainingRun` with epoch history, selected epoch, parameter count and elapsed seconds. The checkpoint contains the highest validation accuracy model, with the earliest epoch selected on ties. Reload that checkpoint to evaluate the selected model. |
| `training.save_checkpoint(path, model, optimizer, ...)`, `load_checkpoint(path, model, ...)` | Store model and optimiser state plus selection metadata, and restore model state with optional optimiser restoration. |
| `utils.count_trainable_parameters(model)` | Counts scalar parameters with gradients enabled. |
| `evaluation.evaluate_classifier(model, loader, device)` | Evaluates a supplied loader in inference mode. |
| `evaluation.evaluate_validation(model, data, device, ...)`, `evaluate_clean_training(model, data, device, ...)` | Evaluate the deterministic validation and clean training views. |
| `evaluation.evaluate_held_out_test(model, root, data, device, ...)` | Explicitly loads the official test partition and applies the development data's fitted channel statistics. Use this only after freezing the model and protocol. |
| `evaluation.experiment_metrics(run, ...)`, `generalisation_gap_pp(clean_train, held_out_test)` | Produce CSV-ready metric fields with accuracies in percent and gaps in percentage points. |

For final evaluation, use the recorded group release and [checkpoint-only baseline procedure](docs/REPRODUCTION_ENVIRONMENT.md). Do not call `evaluate_held_out_test` until condition choices and the release are recorded. Reload the selected checkpoint and calculate clean training metrics separately. Pass both outputs to
`experiment_metrics`. Training and validation losses come from the selected
epoch. Add run identifiers, the actual commit and configuration, artifact paths
and environment evidence to match the remaining columns in
[experiment_results.csv](experiment_results.csv).
