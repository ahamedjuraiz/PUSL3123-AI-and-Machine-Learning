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
| ML-005 | Shared data/training framework | Juraiz | Tested | Merged through PR #3; independent static review, 13/13 CPU tests and synthetic CNN smoke checks passed; Colab: 13/13 tests, real training partition and T4 smoke run passed; non-finite-loss regression fix pending validation in PR #5. |
| ML-006A | E1 MLP | Juraiz | Not started | Three trainable layers; common pipeline; metrics and loss plots |
| ML-006B | E2 baseline CNN | Shamha | Tested | Provisional 32/64-channel CNN (3 trainable layers, 60,362 parameters); 3/3 CPU tests and synthetic notebook execution passed. Integration after ML-005 fix, Colab validation, protocol freeze and formal runs pending. |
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
- Next: Validate the non-finite-loss regression fix before merging PR #5; integrate and re-test the E2 branch against the corrected framework. Agree the shared protocol, develop E1 and validate E2 on real development data before formal experiments.
- 2026-12-03: Prepared ML-005_Framework_Validation.ipynb for Colab against snapshot `72e93f705c131c18c123ecbacc3715638f3624ed`. Notebook format and code syntax checked; runtime results pending. Includes source hash checks, synthetic suite, isolated non-finite-loss probe, actual training-partition checks, a small smoke run and evidence export. Known non-finite-loss defect remains open; no final experiments authorised.
- 2026-12-03: Colab run `20261203T101611494511Z`: 5/6 stages passed, including source verification, 13/13 tests, official training partition (45,000/5,000) and CUDA checkpoint smoke. Non-finite guard failed. Exact split ID `6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f` remains provisional. Full evidence ZIP retrieved and inspected from personal Drive; [validation summary](validation/evidence/20261203T101611494511Z/validation_summary.json) retained in GitHub. No official test evaluation or coursework experiment results.
- 2026-12-03: Non-finite loss fix and two regression tests implemented on `fix/nonfinite-loss-guard`, [PR #5](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/5). Runtime checks pending; do not merge until tests pass.
- 2026-12-03: ML-006B provisional CNN, configuration, tests and Exercise 2 notebook implemented on `feature/shamha-baseline-cnn`. [Development verification](docs/EXERCISE_2_DEVELOPMENT.md): 3/3 new CPU tests, notebook code cells and run-control probes passed; no official data accessed. Synthetic outputs are not coursework results. Architecture, formal epochs, shared split and dependency environment remain subject to agreement and verification.
- Status vocabulary: Not started, Planned, In progress, Implemented, Tested, Reviewed, Complete, Blocked.
