# Report status
3,000 words excluding references and individual contributions. Contributions at start; exercises in order; conclusion and references at end. Content 60%, presentation 20%, code 20% per exercise.

| Section | Owner | Provisional words | Status |
|---|---|---:|---|
| Individual contributions | All | Excluded | Not started |
| Introduction | All | 100 | Planned |
| E1 MLP | Juraiz | 700 | Planned — approved training verified, original loss/accuracy figures visually audited; restoration and held-out evaluation pending |
| E2 CNN | Shamha | 550 | Planned — approved three-seed training and independent checkpoint restoration verified; held-out evaluation and final discussion pending |
| E3 regularisation | Amandi | 900 | Planned |
| E4 width | Juraiz | 300 | Planned — synthetic preflight passed; formal results pending |
| E4 depth | Shamha | 300 | Planned |
| Conclusion | All | 150 | Planned |
| References | All | Excluded | Not started |

Amandi coordinates integration. Each member writes and verifies their own sections. Use verified results and literature; do not draft findings from hypothetical results. Use British English. Confirm required referencing style. Record figures and citations with evidence locations before final audit.

E1 report evidence plan: `docs/EXERCISE_1_FINAL_HANDOVER.md` on PR #9. Provisional allocation: method/architecture 200, results 170, analysis/limitations 330 words. Use only verified final-run outputs for final findings; no test results yet.

E2 pilot evidence: `results/pilots/E2_CNN/20261203T141913366910Z-4e5dce29/`; executed notebook `notebooks/Exercise_2_CNN_Pilot.ipynb`. Compare pilot curves for protocol decisions only. Pilot evidence only; later approved repeated-seed training is recorded below.

E2 final evidence plan: `notebooks/Exercise_2_CNN_Final.ipynb` (PR #11). Provisional allocation: architecture/method 150, matched results 150, critical comparison/limitations 250 words. Use verified final clean training/test accuracy, loss curves, parameters, mean and sample SD and generalisation gaps; preflight is not experiment evidence.

- E1: approved repeated-seed training verified (PR #10, run 20261203T191855404613Z); use `results/training/E1_MLP/20261203T191855404613Z/` on main (merged PR #10) for validation-only analysis. Held-out accuracy and final train-test gap pending; do not present validation accuracy as test accuracy.

- E2: approved repeated-seed training verified (PR #12, run 20261203T192959262391Z); use `results/training/E2_CNN/20261203T192959262391Z/` for validation-only analysis and matched learning curves. Test accuracy and train–test gaps are not yet available.

Follow-up: both approved baseline training runs verified; six seed records in `results/training/verified_baseline_runs.csv`. Final test metrics remain pending. E4 width and depth proposals prepared, exact decisions and runs pending. Four new literature entries covering CNN feature learning, dropout, augmentation, and depth/optimisation are in the ledger. Confirm referencing style and deadline through DLE/module leader; not specified in provided brief.

E1 figure evidence: original train_loss.png and train_accuracy.png in the private run folder, 2160 × 1320 pixels at ~300 dpi, inspected visually and trends cross-checked with original epoch CSV. Report captions must distinguish epoch-wise training accuracy/loss from selected-checkpoint clean training metrics, explain mean ± sample SD over n=3, and use matched axes with E2. No final PDF figure integration assessed yet.
