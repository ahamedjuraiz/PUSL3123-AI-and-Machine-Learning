# Exercise 3 development record — PUSL3123
Updated: 2026-12-05. Owner: Amandi. Status: In progress (development milestone only).

## Scope and frozen contract
Exercise 3 (17 marks) requires independent dropout and augmentation comparisons against the unchanged Exercise 2 CNN; identical partitions and comparable settings; training/test accuracy and their difference; comparative figures/tables and critical discussion. See `configs/exercise3.yaml`, `configs/baseline.yaml`, `EXPERIMENT_PROTOCOL.md` and `docs/E3_E4_CONFIGURATION_FREEZE.md`.

- Reference only: E2 run `20261203T192959262391Z`; source `e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7`. Do not retrain/reselect.
- E3-DROPOUT: p=0.5 after flattening, before classifier; no augmentation. E3-AUG: unchanged CNN, RandomCrop(32, padding=4, padding_mode="constant", fill=0), then RandomHorizontalFlip(p=0.5), before tensor conversion and normalisation; training only, no dropout.
- Three trainable layers (two convolutions, one classifier), 60,362 parameters each. Exact saved 45,000/5,000 split, seed 42; official 10,000-image test partition reserved. Reuse training-only normalisation. Seeds 42, 123, 2026; ten fixed epochs, Adam lr=0.001, weight decay=0, batch 128, workers 0, deterministic settings, cross-entropy on logits. Select maximum validation accuracy, earliest epoch on ties. Clean training and validation use deterministic transforms and eval mode.

## Development history
| Commit | Change and evidence |
|---|---|
| `5bef025` | `src/models/regularised_cnn.py`; environment and model-check notebooks under `validation/` |
| `ca4c26f` | `src/regularisation.py`; `validation/Exercise_3_Augmentation_Check.ipynb` |
| `731c0f2` | `tests/test_regularisation.py`; `validation/Exercise_3_Regression_Check.ipynb`; regression evidence directory |
| `165c6c4` | `src/e3_experiment.py`; `notebooks/Exercise_3_Regularisation.ipynb`; `validation/Exercise_3_Notebook_Preflight.ipynb`; synthetic run evidence |
| `8d06771` | Scoped `.gitattributes` and two CSV byte restorations; committed tree `c50a8aa690a90fa0ccac661a8bab3f8045b74e0c` |

Feature branch `feature-amandi-e3-regularisation`; original main snapshot `e5d5592946fdbeb5cb52a18051ae537234708a9b`. Local Git screenshots confirm clean branch and synchronised remote-tracking ref after the integrity commit. No main integration or PR approval claimed.

## Recorded verification
- Environment notebook: initial T4 access check; recheck in fresh formal runtime. CPU regression environment: Python 3.13.18, torch 2.14.1+cpu, torchvision 0.29.1+cpu, NumPy 2.4.6, PyYAML 6.0.4, pytest 8.4.2, Matplotlib 3.10.0.
- Model checks: three trainable layers, 60,362 parameters, training/eval dropout behaviour, finite gradients and identical evaluation outputs with identical baseline weights. Augmentation checks: configuration/order, seeded variation, deterministic clean views, saved split and synthetic training-only statistics/isolation. See executed notebooks above.
- `validation/evidence/E3_REGRESSION/`: corrected logs record 12 E3 tests passed (10.15 s) and 48 total tests passed (3.93 s). The full suite includes the 12 E3 cases. The first attempt was reported as 47/48 due to missing `experiment_results.csv` in the temporary source archive; including the CSV resolved the failure without changing test logic. Original failed attempt retained separately as instructed; not in the committed snapshot.
- `validation/evidence/E3_NOTEBOOK_PREFLIGHT/20261205T154806363027Z_E3_preflight/`: completed CPU synthetic run, two conditions, seed 42, two epochs each, four epoch records and two selected checkpoints. Both selected epoch 1 at tied validation accuracy; recorded restoration and clean-training metrics. The adjacent regression text log records 48 passed in 4.41 s. No official test access recorded; test fields blank. These synthetic values are not coursework findings.
- Independent raw SHA-256 audit of the staged snapshot matching the committed tree: 6/6 regression evidence files and 12/12 notebook run files match original manifests; both source manifests match all 30 listed files each. The two synthetic checkpoints and metric CSVs are included. Scoped Git attributes preserve original bytes; original manifest values were not replaced. Earlier line-ending discrepancies prompted the repair; the final Git index required only the attributes file and two CSV changes, not all proposed replacement files. No claim of independent checkpoint tensor restoration in this audit.

## Quality gates and next action
| Gate | Status | Evidence / next action |
|---|---|---|
| Frozen configuration and component behaviour | PASS | Synthetic regression and model notebooks |
| Saved synthetic workflow | PASS | Two fits and recorded restoration; 48-test log |
| Evidence byte integrity | PASS | 18/18 hashes; 30/30 each source manifest; committed tree matches staged tree |
| Independent checkpoint restoration and repeat fresh execution | NOT CHECKED | Stage B: strictly restore saved states and compare validation and clean-training metrics |
| Formal runner robustness | NOT CHECKED | Verify exact committed source provenance, failure/partial evidence, environment, archive allowlist, split and real training-only statistics before authorising formal training |
| Formal six-run evidence | NOT CHECKED | Stage C after full preflight; preserve 60 epoch rows, selected states, metadata, histories, manifests and independently verified metrics |
| Formal comparison reproduction | NOT CHECKED | Verify baseline CSV compatibility, aggregates, paired seed differences, figures and portable results mode using actual formal outputs |
| Held-out release binding and evaluation | NOT CHECKED | Evaluation hard-locked in current runner; implement and test exact formal run/selection bindings, rejection of missing/template/incomplete release and overwrite protection without official test access |
| Report and final packaging | NOT CHECKED | Shared report access blocked; confirm edit rights, verified literature, final findings, owner review and clean extracted ZIP/PDF audit |

The development notebook defaults to synthetic preflight. Formal training code is implemented but unexecuted on CIFAR-10; do not enable until Stage B acceptance and applicable agreement. The current evaluation entry point is locked, not a completed evaluation implementation. Reuse original E2 test evidence only after genuine separate group release; do not use synthetic selection digests for release. Preserve the existing `experiment_results.csv` (18 E4 records) and `results/training/verified_baseline_runs.csv` (six baseline records). No synthetic records belong in either formal register.

Next owner: Amandi, Stage B. Review technical gates with the group and retain full evidence; no official test extraction, loading or evaluation until genuine approval and validated release safeguards. Report integration remains pending shared document access and verified formal findings.
