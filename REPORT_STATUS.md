# Report status
3,000 words excluding references and individual contributions. Contributions at start; exercises in order; conclusion and references at end. Content 60%, presentation 20%, code 20% per exercise.

| Section | Owner | Provisional words | Status |
|---|---|---:|---|
| Individual contributions | All | Excluded | Not started |
| Introduction | All | 100 | Planned |
| E1 MLP | Juraiz | 700 | Planned — method and rubric evidence map prepared in PR #9; final findings pending |
| E2 CNN | Shamha | 550 | Draft — development comparison, figures and regeneration verified; evaluation-only verification passed; actual test results, final word count and review pending |
| E3 regularisation | Amandi | 900 | Planned |
| E4 width | Juraiz | 300 | Planned |
| E4 depth | Shamha | 300 | Planned |
| Conclusion | All | 150 | Planned |
| References | All | Excluded | Not started |

Amandi coordinates integration. Each member writes and verifies their own sections. Use verified results and literature; do not draft findings from hypothetical results. Use British English. Confirm required referencing style. Record figures and citations with evidence locations before final audit.

E1 report evidence plan: `docs/EXERCISE_1_FINAL_HANDOVER.md` on PR #9. Provisional allocation: method/architecture 200, results 170, analysis/limitations 330 words. Use only verified final-run outputs for final findings; no test results yet.

E2 pilot evidence: `results/pilots/E2_CNN/20261203T141913366910Z-4e5dce29/`; executed notebook `notebooks/Exercise_2_CNN_Pilot.ipynb`. Compare pilot curves for protocol decisions only. No final test performance or repeated-seed findings yet.

E2 final evidence plan: `notebooks/Exercise_2_CNN_Final.ipynb` (PR #11). Provisional allocation: architecture/method 150, matched results 150, critical comparison/limitations 250 words. Use verified final clean training/test accuracy, loss curves, parameters, mean and sample SD and generalisation gaps; preflight is not experiment evidence.

- E1: approved repeated-seed training verified (PR #10, run 20261203T191855404613Z); use `results/training/E1_MLP/20261203T191855404613Z/` on PR #10 for validation-only analysis. Held-out accuracy and final train-test gap pending; do not present validation accuracy as test accuracy.

- E2: approved repeated-seed training verified (PR #12, run 20261203T192959262391Z); use `results/training/E2_CNN/20261203T192959262391Z/` for validation-only analysis and matched learning curves. Test accuracy and train–test gaps are not yet available.

Follow-up: both approved baseline training runs verified; six seed records in `results/training/verified_baseline_runs.csv`. Final test metrics remain pending. E4 width and depth proposals prepared, exact decisions and runs pending. Four new literature entries covering CNN feature learning, dropout, augmentation, and depth/optimisation are in the ledger. Confirm referencing style and deadline through DLE/module leader; not specified in provided brief.

E2 closure: `docs/EXERCISE_2_REPORT_DRAFT.md`, `docs/EXERCISE_2_CLOSURE.md`, `results/comparison/E1_E2/`; regenerate comparison via `scripts/compare_baselines.py`. All test fields pending, no substitution with validation. Verify-only wrapper passed 23 tests and original evidence checks; comparison figures and regeneration verified; release only after group agreement, then complete test comparison and final submission notebook.
