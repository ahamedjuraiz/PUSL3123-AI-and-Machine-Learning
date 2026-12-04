# Report claim map
External-source details and access levels: evidence-ledger.csv. This map connects each report claim to verified project evidence or a qualified literature claim.

| ID | Section | Supported claim | Evidence | Qualification |
|---|---|---|---|---|
| M01 | E1/shared | CIFAR-10 official 50k/10k; project split 45k/5k | Brief PDF p.3 (printed p.4); E1-S01; configs/splits/cifar10_split.json | Project split is separate from dataset documentation |
| M02 | E1/E2 | Raw logits and class indices for cross-entropy; Adam moment estimates | E1-S02/E1-S04, E1-S03; frozen source/config | No claim Adam is optimal; distinguish docs from runtime version |
| R01 | E1 | 1,707,274 params; 52.83 ± 0.48% validation, 73.46 ± 3.84% clean training | E1 aggregate/selected CSVs; independent restoration | n=3, one split; selected epochs differ |
| R02 | E1 | Training loss 1.654→0.801; validation loss minimum 1.411 at epoch 3 then 1.562 at epoch 10 | E1 epoch CSV; inspected plot | Consistent with overfitting; confidence/calibration unmeasured |
| R03 | E2 | 60,362 params; 71.68 ± 0.72% validation, 83.38 ± 2.93% clean training | PR #12 and PR #18 selected_comparison.csv | Development only |
| R04 | E2 | CNN validation advantage 18.85 pp, 96.46% fewer parameters | PR #18; E2-S01 and E3-S02 for architectural explanation | Architecture/capacity change together; not proof of causal isolation or faster training |
| R05 | E1/E2 | Exact saved-checkpoint restoration | PRs #15 and #17 | Not independent retraining or held-out accuracy |
| P01 | E3 | Dropout can reduce co-adaptation; label-preserving augmentation may increase robustness | E3-S01 publisher abstract; E3-S02 original sections | Candidate hypotheses, not observed effects |
| P02 | E4 | Width increases capacity; added depth can affect optimisation | E4-S01; architecture proposals | Literature on much deeper networks cannot predict our shallow results |
| G01 | E1–E3 | Official test accuracy and train–test gap | Pending released evaluation | NOT CHECKED |
| G02 | E3 | Effects of regularisation | Pending formal results verification | NOT CHECKED; synthetic results excluded |
| R06 | E4 depth | D2/D3/D4 selected validation 71.68/73.60/74.83%; paired gains 1.92/3.15 pp; lower epoch-ten training losses | results/training/E4_DEPTH/20261204T062554392727Z-e69f8cb3/aggregate_metrics.csv and paired_summary.csv | Three seeds on one split; validation-only; all six E4 labels remain separate |
| R07 | E4 depth | D2/D3/D4 parameters 60,362/97,290/134,218; MACs 5.64/15.08/24.52 M; increasing train–validation gaps | results/training/E4_DEPTH/20261204T062554392727Z-e69f8cb3/VERIFICATION.md | Depth and capacity change together; MACs not measured runtime; no test-performance or significance claim |
| R08 | E4 width | W16/W32/W64 selected validation 68.66/71.68/72.80%; sample SD 0.35/0.72/0.14 pp; paired wide–medium gain 1.12 ± 0.58 pp | results/training/E4_WIDTH/20261204T053754745235Z/aggregate_metrics.csv and paired_summary.csv | n=3, one split; no significance or held-out claim |
| R09 | E4 width | Parameters 25,578/60,362/157,578; MACs 1.64/5.64/20.73 M; mean epoch-ten train loss 0.764/0.530/0.393 and wider train–validation gaps | results/training/E4_WIDTH/20261204T053754745235Z/epoch_metrics.csv, aggregate_metrics.csv and VERIFICATION.md | Width changes classifier input as well; MACs not measured runtime; overfitting interpretation qualified |
| R10 | E4 width | Nine exact checkpoint restorations on matched T4 | results/validation/E4_WIDTH_checkpoint/20261204T081055992082Z-30c272b6/restoration.csv | Not independent retraining or test performance |
| R11 | E1 | Clean selected-checkpoint training loss 0.759 ± 0.106; clean train–validation gap 20.64 ± 3.52 pp | results/training/E1_MLP/20261203T191855404613Z/aggregate_metrics.csv and selected_metrics.csv | Gap calculated per seed before averaging; clean fixed-weight evaluation differs from training during weight updates; not test gap |

| R12 | E4 combined | D4 exceeds W64 by 2.03 pp in observed selected validation accuracy, with fewer parameters (134,218 vs 157,578) but more MACs (24.52 vs 20.73 M); W32 and D2 reproduce baseline metrics separately | Both original aggregate CSVs; combined notebook results-mode table (PR #27) | Descriptive cross-axis comparison, not a factorial experiment, matched compute comparison or test claim |

Rechecked official dataset page, Adam conference metadata, and CrossEntropyLoss documentation 2026-12-04. Dataset technical report is listed by the official site but full text could not be retrieved in this check. Preserve prior source access levels; verify additional passages before expanding claims.

- Requirements are governed by the actual brief rechecked 4 December 2026, not by research literature or the report-writing methodology. See `docs/ASSESSMENT_CONTRACT_AND_REPORT_AUDIT.md`. Existing external literature access levels unchanged; no new full-text verification claimed.
