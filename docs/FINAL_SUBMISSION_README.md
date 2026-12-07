# PUSL3123 — Neural network experiments on CIFAR-10

**Audit candidate — not yet approved for submission.** Final approval requires a clean execution audit of this exact archive and documented group confirmation.

## 1. Notebook order

| Exercise | Notebook | Focus |
|---|---|---|
| 1 | `notebooks/Exercise_1_MLP_Submission.ipynb` | Three-layer MLP |
| 2 | `notebooks/Exercise_2_CNN_Portable.ipynb` | Three-layer CNN and MLP comparison |
| 3 | `notebooks/Exercise_3_Regularisation.ipynb` | Independent dropout and augmentation |
| 4 | `notebooks/Exercise_4_Width_and_Depth.ipynb` | Three widths and three depths |

The notebooks introduce the dataset, models and training/evaluation implementation before interpreting the recorded results. The complete shared code is in `src/`; settings and the fixed split are in `configs/`.

## 2. Run the notebooks

First verify the archive using section 5. Use Python 3.13 and the common CPU dependency pins. Open each notebook from the extracted package root using the installed kernel.

```bash
python -m venv .venv
# Activate the environment: Linux/macOS . .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.10.0+cpu torchvision==0.25.0+cpu
python -m pip install -r requirements-portable-cpu.txt
python -m pip check
python -m ipykernel install --user --name pusl3123-cpu --display-name "PUSL3123 CPU"
python -m pytest -q
```

| Mode | Purpose |
|---|---|
| `reproduce_results` (default) | Regenerate the original reported tables and figures from verified evidence; no new formal inference or training. |
| `preflight` | Run synthetic training and implementation checks. Synthetic results are not formal experiment measurements. |
| `train` | Optional new development training using the official archive and matched GPU environment; explicit training safeguards apply. |
| `evaluate` | E1/E2: guarded original-checkpoint evaluation, requiring separately documented new authorisation. E3: replay accepted evidence only. E4 has no test mode. |

Set the mode in the first executable cell and run all cells in a fresh kernel. Use a separate kernel for each mode. Default and preflight modes need no private Drive or GitHub credentials. E3 uses the local extracted package. Keep outputs outside the archive.

Optional formal reproduction uses the official CIFAR-10 archive (https://www.cs.toronto.edu/~kriz/cifar.html) and the GPU environment in `requirements-colab-observed.txt`. E3 requires separately approved new-campaign and provenance inputs. Do not repeat official inference for packaging, overwrite original evidence or select models using test performance.

## 3. Reproduce the experiments

The default mode reproduces the reported numerical tables and figures from the original recorded runs; it does not train new models or perform new test inference. Preflight exercises real model construction, optimisation and evaluation on synthetic inputs. The optional development training routes below provide independent training on CIFAR-10 without changing the recorded results. Exact results may differ across hardware or software versions.

### Shared settings

| Setting | Value |
|---|---|
| Dataset | Official CIFAR-10 Python archive, `cifar-10-python.tar.gz` |
| Training / validation / test | 45,000 / 5,000 / 10,000 |
| Saved split | `configs/splits/cifar10_split.json`; split seed 42 |
| Model seeds | 42, 123, 2026 |
| Training budget | 10 epochs per condition and seed |
| Loss / optimiser | Cross-entropy / Adam |
| Learning rate / weight decay | 0.001 / 0 |
| Batch size / workers | 128 / 0 |
| Checkpoint selection | Maximum validation accuracy; earliest epoch on ties |
| Normalisation | Training-only channel mean (0.4916557226, 0.4823340591, 0.4466792410), SD (0.2470811603, 0.2435086963, 0.2615806649) |
| Recorded GPU environment | Tesla T4, CUDA 13.0, torch 2.14.1+cu130, torchvision 0.29.1+cu130, numpy 2.4.6; see `requirements-colab-observed.txt` |

Obtain the archive from https://www.cs.toronto.edu/~kriz/cifar.html. Required SHA-256: `6d958be074577803d12ecdefd02955f39262c83c16fe9348329d7fe0b5c001ce`. Keep the dataset and new outputs outside the extracted package. The saved split, not a regenerated random partition, is used. Formal training paths extract only the five training batches and class metadata; test images are not used for optimisation or selection.

### Executable implementation map

| Component | Source and entry point |
|---|---|
| Dataset and preprocessing | `src/dataset.py`: `prepare_cifar10`, `make_loader` |
| Exercise 1 | `src/mlp.py`: `CIFAR10MLP` (3072 → 512 → 256 → 10) |
| Exercise 2 | `src/models/cnn.py`: `BaselineCNN` (32, 64 channels) |
| Exercise 3 | `src/models/regularised_cnn.py`: `DropoutCNN` (p = 0.5); `src/regularisation.py`: `build_augmentation` (32 × 32 crop with padding 4 and horizontal flip p = 0.5); `src/e3_experiment.py`: `run_one`, `execute` |
| Exercise 4 | `src/models/cnn.py` and `src/models/depth_cnn.py`: `BaselineCNN`, `DepthCNN`; widths (16,32), (32,64), (64,128); depths 2, 3, 4 convolutions |
| Training and selection | `src/training.py`: `train_one_epoch`, `fit`, `load_checkpoint` |
| Evaluation | `src/evaluation.py`: `evaluate_classifier`, `evaluate_clean_training`, `evaluate_validation`, `evaluate_held_out_test`; `src/heldout_baseline.py`: `evaluate_saved_baseline` |

E1, E2 and E4 contain readable original source excerpts and executable cells loading the pinned historical implementations. E3 imports and executes the shared package modules; set `SHOW_SOURCE = True` in its first code cell to display the actual definitions alongside the demonstrations.

### Optional E1, E2 and E4 development training

In the respective notebook's first executable cell set `MODE = "train"`, `CONFIRM_TRAIN = True`, and `ARCHIVE_PATH` to the absolute path of the verified archive. Set `OUTPUT_ROOT` to a new external directory whose final component is respectively `e1_reproduction_outputs`, `e2_reproduction_outputs`, or `e4_reproduction_outputs`. Leave all held-out settings unset. Use a fresh matched GPU kernel; E1/E4 allow a documented approved numerical-environment deviation, E2 requires the recorded GPU/core package versions. Run all cells. E1 and E2 train three models each; E4 trains 18 models across six conditions. Compare new selected development metrics and learning curves with the original records under `results/training/`; never overwrite those records.

### Optional E3 independent development reproduction (examiner)

The E3 notebook's historical `train` mode reproduces the original controlled campaign infrastructure and requires a new, genuine group authorisation, a verified historical source archive and a new single-run permit. Those private workflow inputs are not needed to inspect the implementation or reproduce the recorded tables and figures. The original campaign is complete; do not fabricate an approval, reuse old permits or rerun it for submission.

For independent **development-only** reproduction, the examiner can call the exact shared `run_one` training function directly on a fresh copy of the fixed development data, using the following separate example. Run from the extracted package root in a fresh matched GPU environment. Set the two absolute paths to the existing official archive and a new directory outside the package. This is an independent run of the ML method, not a continuation of the original formal campaign; it does not produce new official test values or modify historical records.

```python
from pathlib import Path
import os
os.environ.setdefault("CUBLAS_WORKSPACE_CONFIG", ":4096:8")

import numpy as np
import torch
from src import e3_experiment as e3
from src.dataset import prepare_cifar10
from src.regularisation import build_augmentation
from src.utils import save_json

root = Path.cwd().resolve()
archive = Path("/absolute/path/cifar-10-python.tar.gz")
output = Path("/absolute/path/e3_independent_development").resolve()

assert not output.is_relative_to(root) and not output.exists()
assert archive.is_file()
e3.check_config(root)
for name, expected in e3.FROZEN_SOURCE_HASHES.items():
    path = root / ("provenance/e3_frozen/EXPERIMENT_PROTOCOL.md"
                   if name == "EXPERIMENT_PROTOCOL.md" else name)
    assert e3.digest_file(path) == expected

environment = e3.environment()
e3.check_formal_environment(environment)
device = torch.device("cuda")
output.mkdir(parents=True, exist_ok=False)
e3.extract_training(archive, output / "data")
save_json(output / "environment.json", environment)

epochs, selected = [], []
for condition in e3.CONDITIONS:
    data = prepare_cifar10(output / "data",
                         root / "configs/splits/cifar10_split.json",
                         download=False, augmentation=build_augmentation(condition))
    assert data.split.split_id == e3.SPLIT_ID
    assert np.allclose(data.mean, e3.MEAN, rtol=0, atol=1e-9)
    assert np.allclose(data.std, e3.STD, rtol=0, atol=1e-9)
    views = (data.train, data.validation, data.clean_train)
    assert tuple(map(len, views)) == (45000, 5000, 45000)
    for seed in e3.SEEDS:
        meta = {"mode": "independent_development", "condition": condition,
                "seed": seed, "split_id": data.split.split_id}
        rows, metrics = e3.run_one(condition, seed, views, device, 10, 128,
                                   output / condition / str(seed), meta)
        epochs.extend(rows)
        selected.append(metrics)

assert len(selected) == 6 and len(epochs) == 60
assert all(row["test_accuracy"] is None for row in selected)
e3.write_csv(output / "epoch_metrics.csv", epochs)
e3.write_csv(output / "selected_metrics.csv", selected)
```

The example uses the original training and checkpoint-restoration function; six independent development runs produce new checkpoints and metrics only. Compare with `results/training/E3_REGULARISATION/aggregated_training/` and the unchanged E2 baseline. The E3 notebook's default and `evaluate` modes replay the original accepted test evidence, rather than independently repeating official inference.

### Original held-out evaluation

The original E1/E2 checkpoint directories are `checkpoints/20261203T191855404613Z` and `checkpoints/20261203T192959262391Z`. E1 uses `ORIGINAL_RUN_DIR`; E2 uses `ORIGINAL_RUN_PATH`. The existing evaluation implementation also requires `ARCHIVE_PATH`, `RELEASE_PATH` (the actual group release under `configs/heldout_group_release_2026-12-06.json`), and separately documented new authorisation before setting `CONFIRM_NEW_HELDOUT`. The original evaluations are complete; do not repeat inference for packaging. E3 original checkpoints are restored from the six original training archives, and its original test metrics are verified against the accepted evidence. The shared test evaluation function is supplied for inspection. E4 does not use the test partition.

## 4. Original experimental evidence

Original E1/E2 bundles are under `checkpoints/`. The builder recognises the two separately verified E1 archive digests and independently checks the 23 original member hashes from the pinned notebook inventory; the historical and repackaged ZIP digests are not interchangeable. E3's six formal run archives and its original historical test export are preserved verbatim. The original E3 test export records that group approval was not verified at execution time; any later acceptance applies to reporting the existing evidence, not retroactive authorisation. The genuine decision and its hash must be reviewed separately. The historical protocol at `provenance/e3_frozen/EXPERIMENT_PROTOCOL.md` is byte-identical to the frozen training protocol; the root `EXPERIMENT_PROTOCOL.md` contains dated amendments. Never substitute one for the other in provenance checks. The exact 45,000/5,000/10,000 partitions and frozen seeds are unchanged. E4 never uses the official test partition.

## 5. Verify package integrity

From the extracted package root, before creating outputs or environments:

```python
import hashlib, json
from pathlib import Path
root = Path.cwd()
m = json.loads((root/'sha256_manifest.json').read_text())
actual = {p.relative_to(root).as_posix() for p in root.rglob('*') if p.is_file()}
assert actual == set(m) | {'sha256_manifest.json'}
assert all(hashlib.sha256((root/n).read_bytes()).hexdigest() == h for n,h in m.items())
print('Manifest PASS', len(m))
```

`package_status.json` records the reported source commit and both source and packaged notebook hashes. The builder normalises cell IDs and nbformat minor version in the package copy only; source code and output content are unchanged. Retain the source and candidate manifests.

## 6. Final audit

Record all eight execution results, independent output hashes, formal numerical comparisons, any deviations and the exact candidate ZIP hash. Audit the PDF separately: brief compliance, word count, report tables/figures/citations, contributions, and layout. Final group approval applies only to the exact audited deliverables. Do not label this candidate approved merely because a ZIP exists.

The E1/E2/E4 partial audit passed with Python 3.13.18, torch 2.10.0+cpu and torchvision 0.25.0+cpu. This does not replace the four-notebook clean-extracted audit. For Colab, use an isolated environment and standard IPython kernel rather than inherited extensions. Record pip check, actual versions, resolved dependencies and kernel smoke-test evidence. Run default and preflight modes in separate fresh kernels, compare code identity (only MODE changes), and retain execution counts, logs, status files and output hashes. Verify reported metrics and figures against the original evidence.
