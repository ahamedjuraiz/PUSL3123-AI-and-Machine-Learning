# Report claim map
External-source details and access levels: evidence-ledger.csv. This map connects each report claim to verified project evidence or a qualified literature claim.

| ID | Section | Supported claim | Evidence | Qualification |
|---|---|---|---|---|
| M01 | E1/shared | CIFAR-10 official 50k/10k; project split 45k/5k | Brief p.4; E1-S01; configs/splits/cifar10_split.json | Project split is separate from dataset documentation |
| M02 | E1/E2 | Raw logits and class indices for cross-entropy; Adam moment estimates | E1-S02/E1-S04, E1-S03; frozen source/config | No claim Adam is optimal; distinguish docs from runtime version |
| R01 | E1 | 1,707,274 params; 52.83 ± 0.48% validation, 73.46 ± 3.84% clean training | E1 aggregate/selected CSVs; independent restoration | n=3, one split; selected epochs differ |
| R02 | E1 | Training loss 1.654→0.801; validation loss minimum 1.411 at epoch 3 then 1.562 at epoch 10 | E1 epoch CSV; inspected plot | Consistent with overfitting; confidence/calibration unmeasured |
| R03 | E2 | 60,362 params; 71.68 ± 0.72% validation, 83.38 ± 2.93% clean training | PR #12 and PR #18 selected_comparison.csv | Development only |
| R04 | E2 | CNN validation advantage 18.85 pp, 96.46% fewer parameters | PR #18; E2-S01 and E3-S02 for architectural explanation | Architecture/capacity change together; not proof of causal isolation or faster training |
| R05 | E1/E2 | Exact saved-checkpoint restoration | PRs #15 and #17 | Not independent retraining or held-out accuracy |
| P01 | E3 | Dropout can reduce co-adaptation; label-preserving augmentation may increase robustness | E3-S01 publisher abstract; E3-S02 original sections | Candidate hypotheses, not observed effects |
| P02 | E4 | Width increases capacity; added depth can affect optimisation | E4-S01; architecture proposals | Literature on much deeper networks cannot predict our shallow results |
| G01 | E1–E3 | Official test accuracy and train–test gap | Pending released evaluation | NOT CHECKED |
| G02 | E3/E4 | Effects of regularisation, width and depth | Pending formal experiments | NOT CHECKED; synthetic results excluded |

Rechecked official dataset page, Adam conference metadata, and CrossEntropyLoss documentation 2026-12-04. Dataset technical report is listed by the official site but full text could not be retrieved in this check. Preserve prior source access levels; verify additional passages before expanding claims.
