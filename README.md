# PUSL3123 — AI and Machine Learning

University of Plymouth / NSBM Green University · Group coursework · 2026–27

A reproducible investigation of CIFAR-10 image classification using PyTorch. The experiments compare multilayer perceptrons and convolutional neural networks, evaluate dropout and data augmentation independently, and investigate the effects of network width and depth on accuracy, generalisation and complexity.

## Experiments

| Exercise | Submission notebook | Investigation |
| --- | --- | --- |
| 1 | [MLP](notebooks/Exercise_1_MLP_Submission.ipynb) | Three trainable linear layers |
| 2 | [CNN](notebooks/Exercise_2_CNN_Portable.ipynb) | Three trainable layers; comparison with the MLP |
| 3 | [Regularisation](notebooks/Exercise_3_Regularisation.ipynb) | Independent dropout and augmentation |
| 4 | [Width and depth](notebooks/Exercise_4_Width_and_Depth.ipynb) | Three widths and three depths |

All experiments use the same saved CIFAR-10 development split (45,000 training and 5,000 validation images), training-only normalisation, Adam, ten epochs and three seeds (42, 123 and 2026). The official 10,000-image test partition is reserved for held-out evaluation; Exercise 4 uses validation results only.

## Selected results

Mean accuracy ± sample standard deviation across three seeds.

| Condition | Validation accuracy (%) | Test accuracy (%) | Trainable parameters |
| --- | ---: | ---: | ---: |
| MLP | 52.83 ± 0.48 | 52.47 ± 0.31 | 1,707,274 |
| Baseline CNN | 71.68 ± 0.72 | 71.33 ± 0.48 | 60,362 |
| Dropout CNN | 73.14 ± 0.75 | 72.98 ± 0.19 | 60,362 |
| Augmented CNN | 71.93 ± 0.23 | 72.38 ± 0.51 | 60,362 |
| Widest CNN (W64) | 72.80 ± 0.14 | Not evaluated | 157,578 |
| Deepest CNN (D4) | 74.83 ± 0.31 | Not evaluated | 134,218 |

See the [experimental results register](experiment_results.csv) and [experimental protocol](EXPERIMENT_PROTOCOL.md) for the complete conditions, metrics and historical evaluation decisions. The original Exercise 3 held-out evaluation occurred before verification of the release; its evidence was preserved and later accepted for reporting as documented in the [acceptance record](docs/E3_EXISTING_TEST_ACCEPTANCE_2026-12-07.md).

## Run the submission notebooks

Use the complete, extracted `PUSL3123_Source_Code.zip` for coursework reproduction, rather than downloading the four notebook files alone. The package contains their supporting modules, configuration, split indices, dependencies, original checkpoints and results. Its README provides the exact reproduction instructions.

For CPU verification, use Python 3.13:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.10.0+cpu torchvision==0.25.0+cpu
python -m pip install -r requirements-portable-cpu.txt
python -m pip check
python -m ipykernel install --user --name pusl3123-cpu --display-name "PUSL3123 CPU"
python -m pytest -q
```

Run the four submission notebooks in the order above, using a separate fresh kernel for each. The default `reproduce_results` mode reproduces the recorded tables and figures; `preflight` exercises training and evaluation on synthetic inputs. Optional real-data training uses the matched GPU environment and the original dataset; see the packaged README and [recorded GPU dependencies](requirements-colab-observed.txt). Do not overwrite historical evidence or repeat official test inference simply to reproduce the report.

## Repository structure

- `notebooks/`: four designated submission notebooks (linked above) and retained historical development notebooks.
- `src/`: shared dataset, model, training and evaluation implementations.
- `configs/`: experimental settings, persisted split and evaluation decision records.
- `results/`: recorded training, evaluation and comparative analysis.
- `tests/`: automated regression and reproducibility checks.
- `provenance/`: frozen historical source records.
- `scripts/`: package preparation and verification utilities.
- `validation/`: retained validation notebooks and execution evidence.
- `docs/`: technical documentation, reproduction notes and release record.

The development notebooks and historical evidence are retained to support traceability; they are not additional coursework deliverables.

## Final release verification

The original submission candidate passed fresh CPU dependency installation, 69 automated tests, all eight default/preflight notebook runs (118 executable cell executions), 333 output-hash checks and 378 numerical comparisons. The final source-code archive contains identical executable and experimental payloads. Administrative status and manifest metadata were updated after the group review and approval reported on 7 December 2026.

See [final submission release](docs/FINAL_SUBMISSION_RELEASE.md) for the exact archive checksum, scope and audit provenance. No additional formal GPU training or held-out inference was performed during finalisation.
