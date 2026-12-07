# Exercise 3 — B2 independent synthetic checkpoint restoration

## Scope and provenance
Saved Colab execution completed 2026-12-05 at 19:32:41 UTC (6 December in Sri Lanka). Input snapshot commit `1074caf73235dbec0fcbff2a0f125dcbfdf900d2`, SHA-256 `fa28224c3c697932bf146ae4a6f1938b14a93c38bd201753ed631d15dc970c44`. Current B1 framework restores A2.4 and B1 checkpoints; this does not rerun historical training.
CPU: Python 3.13.18, torch 2.14.1+cpu, torchvision 0.29.1+cpu. Notebook recorded passing historical evidence/selection checks and 33 B1 source hashes.

## Results
All four checkpoints (two conditions in each historical stage) restored with seed 42, selected epoch 1 and 60,362 trainable parameters. Validation uses 12 synthetic samples and clean training 24. Both stages produced identical values per condition:

| Condition | Validation loss | Validation accuracy (%) | Clean-training loss | Clean-training accuracy (%) |
|---|---:|---:|---:|---:|
| E3-DROPOUT | 2.4414726893107095 | 8.333333333333332 | 2.2786077658335366 | 20.833333333333336 |
| E3-AUG | 2.413501262664795 | 8.333333333333332 | 2.333062171936035 | 16.666666666666664 |

All eight comparisons passed; maximum absolute loss and accuracy differences were zero. Fixed tolerances: loss rtol 1e-6, atol 1e-7; accuracy atol 1e-10 percentage points. Exported rows independently compared with original selected metric JSON and all four checkpoint SHA-256 hashes in the supplied committed archive. All three evidence manifest entries match. ZIP SHA-256 `ab844db38e732e4b661ba4ad0684f6dcd2f99469e3427949e037da4fb94b1a02`, matching notebook output. Four non-empty code cells match prepared notebook; saved execution counters 1–4 and no recorded errors. Review of saved execution is not a new independent rerun.

## Evidence and remaining gates
- `validation/Exercise_3_B2_Checkpoint_Verification.ipynb`
- `validation/evidence/E3_B2/` — restoration_metrics.csv, summary.json, environment.json, sha256_manifest.json.
- No retraining or official test access recorded. Synthetic metrics are not formal CIFAR-10 results; do not add to experiment register.
- B2 execution passed; commit and post-commit integrity pending. B3 deterministic repeat and source provenance, B4 matched GPU and actual training-only preprocessing, B5 readiness approval remain outstanding. Formal training and held-out evaluation stay locked.

## Subsequent committed integrity check
B2 commit `37896823ff2432ecc9879fa0629e4c94ffc952d7` confirmed by Git screenshot and committed archive review. All 36 cumulative evidence manifest entries matched exactly in the prior audit. B1/B2 contribution entries subsequently confirmed by Amandi. This closes B2, not formal readiness.
