# Project status — PUSL3123
Updated: 2026-12-03
Target: 90%+; internal quality target 95%, not a predicted grade.

## Approved ownership
| Member | Responsibilities | Optional consultation |
|---|---|---|
| 1 — Juraiz | Shared framework, E1 MLP, E4 width, corresponding analysis and writing | Shamha |
| 2 — Shamha | E2 CNN, E4 depth, corresponding analysis and writing, code integration and reproducibility | Amandi |
| 3 — Amandi | E3 dropout and augmentation, corresponding analysis and writing, report integration | Juraiz |

Indicative exercise responsibility: 18/50, 15/50, 17/50 assuming equal E4 split; not individual grades. Rebalance by actual effort. All members implement, experiment, analyse, write and validate their work. Peer review is optional.

## Tasks
| ID | Task | Owner | Status | Dependency / acceptance |
|---|---|---|---|---|
| ML-001 | Private repository | Juraiz | Complete | Repository and main verified |
| ML-002 | Member repository access | All | In progress | Juraiz and Shamha access verified; Amandi still to verify own access |
| ML-003 | Repository foundation | Juraiz | Complete | Merged through PR #1; foundation records verified on main. |
| ML-004 | Shared protocol | All; Juraiz coordinates | In progress | Protocol remains provisional. All members review and approve settings before freeze. |
| ML-005 | Shared data/training framework | Juraiz | Tested | Real data validated; loss guard merged in PR #5; 17/17 tests and post-fix T4 smoke passed in E1 pilot. Exact split artifact preserved; common protocol approval pending. |
| ML-006A | E1 MLP | Juraiz | Tested | PR #7 merged; ten-epoch seed-42 pilot verified. PR #9 final notebook implemented; preflight, frozen protocol and formal runs pending. |
| ML-006B | E2 baseline CNN | Shamha | Tested | PR #6 merged; PR #8 matched 10-epoch pilot verified: 20/20 integrated tests, T4 smoke, 71.68% validation accuracy. Final protocol and formal runs pending. |
| ML-007A | E4 width | Juraiz | Not started | Frozen baseline and protocol; three widths |
| ML-007B | E4 depth | Shamha | Not started | Frozen baseline and protocol; three depths |
| ML-007C | E3 regularisation | Amandi | Not started | Frozen baseline; independent dropout and augmentation |
| ML-008 | Report | All; Amandi integrates | Planned | Verified results, evidence ledger and 3,000-word limit |
| ML-009 | Final audit | All; Shamha coordinates code checks | Not started | Reviewed report, four executable notebooks and clean reproduction |

## Decisions and blockers
- 2026-12-03: Use GitHub for versioned development and Google Colab for execution, testing and GPU training; no additional development platform is required. Retain task branches and reproducibility checks.
- Ownership approved by group as reported by Juraiz. Amandi temporarily unavailable; preserve her allocation and allow later protocol review.
- 2026-12-03: Shamha accepted the repository invitation; read/write permissions and foundation files on main verified. No implementation or training verification claimed.
- No experimental configuration frozen; see EXPERIMENT_PROTOCOL.md.
- Submission deadline, referencing style and individual grading mechanism unconfirmed.
- ML-005's CPU synthetic checks passed. The cloud proxy returned HTTP 403 for the official CIFAR-10 download. Coursework experiment results are pending.
- 2026-12-03: Mandatory peer review removed at Juraiz's request. Retain technical validation, versioned changes and group protocol agreement; optional consultation and final team approval remain.
- 2026-12-03: ML-005 post-merge review at `a6fc226` recorded in [PR #3 review](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/3#pullrequestreview-6167463598). Independent hash-verified synthetic suite: 13/13 passed (CPU, Python 3.13.5, torch 2.10.0+cpu, torchvision 0.25.0+cpu; not pinned environment). Temporary three-layer CNN and repeat-seed checks passed. NaN probe confirmed invalid checkpoint can be saved before JSON history fails. No official dataset or GPU verification claimed.
- Next: Both matched pilots verified. Group agrees final epoch budget, seed list and baseline configurations; final notebooks/preflights and formal runs follow approval. No test evaluation before freeze.
- 2026-12-03: Prepared ML-005_Framework_Validation.ipynb for Colab against snapshot `72e93f705c131c18c123ecbacc3715638f3624ed`. Notebook format and code syntax checked; runtime results pending. Includes source hash checks, synthetic suite, isolated non-finite-loss probe, actual training-partition checks, a small smoke run and evidence export. Known non-finite-loss defect remains open; no final experiments authorised.
- 2026-12-03: Colab run `20261203T101611494511Z`: 5/6 stages passed, including source verification, 13/13 tests, official training partition (45,000/5,000) and CUDA checkpoint smoke. Non-finite guard failed. Exact split ID `6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f` remains provisional. Full evidence ZIP retrieved and inspected from personal Drive; [validation summary](validation/evidence/20261203T101611494511Z/validation_summary.json) retained in GitHub. No official test evaluation or coursework experiment results.
- 2026-12-03: Non-finite loss fix and two regression tests implemented on `fix/nonfinite-loss-guard`, [PR #5](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/5). Subsequent Colab regression run passed all 15 tests; PR #5 merged.
- 2026-12-03: Regression notebook saved with outputs on main; verified 11 source files at `6de7dad8b7e0968ea8e78befabfd829b8116b77c`, 15/15 tests passed in 3.04 s (Python 3.13.18, torch 2.14.1+cpu, torchvision 0.29.1+cpu). The saved notebook was synchronised to the fix branch to resolve the add/add conflict. PR #5 merged at `758b0d5f193ef8ba5a48c8e47dfb75b487b33f25`; guards, regression tests and notebook outputs verified on main. No post-fix real-data GPU run or frozen protocol claimed.
- 2026-12-03: Original ML-005 evidence ZIP inspected; exact 45,000/5,000 index arrays are disjoint and recomputed SHA-256 matches the recorded split ID. Split remains provisional. E1 pilot reuses the original split file from Drive.
- 2026-12-03: [PR #7](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/7) adds the proposed MLP (3072–512–256–10, 1,707,274 parameters), two model tests, and seed-42 ten-epoch pilot. Notebook pins source snapshot `923a41322392a3c91a9c8fbd42e4518ea56d6fa9`, checks split and normalisation, runs post-fix GPU smoke, then exports pilot-only results to Drive. Code read-back verified; runtime results pending. Proposed 30 final epochs and three seeds remain unapproved. No held-out test evaluation.
- 2026-12-03: E1 pilot 20261203T115826224365Z verified in saved notebook and Drive epoch CSV: 17/17 tests, post-fix GPU smoke passed, 10 epochs, seed 42, 1,707,274 parameters, validation accuracy 53.36%, clean training accuracy 75.5667%, selected epoch 10, 115.9039 s. Validation loss minimum at epoch 3 (1.38645) and rose to 1.55591 at epoch 10; clean training–validation accuracy gap 22.2067 pp. Pilot only, no test evaluation. PR #7 merged at `166e16893bf839aba8ba512dc046920c4b7fec7c`. Evidence under `results/pilots/E1_MLP/20261203T115826224365Z/`; full artifacts in [Drive](https://drive.google.com/drive/folders/1JVrxcN9ZcZM0GDn35qCN1ETIdxzZ9X8Z).
- Exact provisional split copied from E1 Drive artifact to `configs/splits/cifar10_split.json`; sizes, exhaustive disjoint coverage, stored identifier and read-back verified. Group approval still pending.
- 2026-12-03: Inspected Shamha's [PR #6](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/6) and development evidence at `dfb81ab9a3245a889e3c5ee5aa2fec4256ec1b24`: proposed CNN 32/64 channels, two convolutions and one classifier, 60,362 parameters. Three CNN tests reported passed; no real-data pilot recorded. PR previously had merge conflicts with main; now resolved. Shamha retains ownership; run integrated tests and matched 10-epoch seed-42 pilot using `configs/splits/cifar10_split.json`. Keep test set untouched. Final budget pending both baseline curves.
- 2026-12-03: Reconciled the E2 branch tracker against current main after conflict resolution. Preserved E1 pilot and ML-005 regression evidence and Shamha's [development verification](docs/EXERCISE_2_DEVELOPMENT.md). CNN source, tests and notebook unchanged; integrated suite and real-data pilot pending. No final experimental configuration frozen.
- 2026-12-03: PR #6 merged by repository owner at `f50dafd5d6d3fa9d0c435a3da2a960b978e6feb3`; CNN source, test files, notebook, MLP files and corrected tracker verified on main. Integrated test execution evidence not yet recorded; merge does not constitute technical validation. Shamha must run the full suite and matched development pilot before protocol freeze or formal experiments.
- 2026-12-03: [PR #9](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/9) prepares `notebooks/Exercise_1_MLP_Final.ipynb` with embedded pinned integrated source/split at `e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7`, a default synthetic preflight, explicit frozen-protocol approval gate, repeated-seed checkpoint selection before held-out evaluation, per-seed/aggregate metrics, figures and report handover. Pilot retained. JSON and repository read-back verified; preflight execution and final experiments not yet performed. Final budget/seed list not approved.
- 2026-12-03: Shamha executed [PR #8](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/8) CNN pilot and saved outputs at `f0b21308d85337f098f2a87c50100d45ae6b9795`; source snapshot `e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7`. Run 20261203T141913366910Z-4e5dce29: 20/20 tests passed (4.94 s), seven stages PASS, shared split/normalisation and E1 GPU/package environment matched, T4 smoke passed. Ten epochs, seed 42; 60,362 parameters; validation accuracy 71.68%, clean training accuracy 84.60%, clean training–validation gap 12.92 pp; selected epoch 10, minimum validation loss epoch 9, 132.78 s. All 15 manifest-listed artifacts matched SHA-256 via downloaded bytes or Drive checksums. Checkpoint not independently reloaded outside Colab. [Pilot evidence](results/pilots/E2_CNN/20261203T141913366910Z-4e5dce29/VERIFICATION.md); [private Drive folder](https://drive.google.com/drive/folders/1C4S-y_Hnt8YzR7rm0gP6rgtRmkKgjs_E). No held-out test evaluation, no final protocol approval. Preserve E1 evidence and PR #9 preparation.
- Status vocabulary: Not started, Planned, In progress, Implemented, Tested, Reviewed, Complete, Blocked.
