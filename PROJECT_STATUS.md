# Project status — PUSL3123
Updated: 2026-12-03
Target: 90%+; internal quality target 95%, not a predicted grade.

## Approved ownership
| Member | Responsibilities | Reviewer |
|---|---|---|
| 1 — Juraiz | Shared framework, E1 MLP, E4 width, corresponding analysis and writing | Shamha |
| 2 — Shamha | E2 CNN, E4 depth, corresponding analysis and writing, code integration and reproducibility | Amandi |
| 3 — Amandi | E3 dropout and augmentation, corresponding analysis and writing, report integration | Juraiz |

Indicative exercise responsibility: 18/50, 15/50, 17/50 assuming equal E4 split; not individual grades. Rebalance by actual effort. All members implement, experiment, analyse, write and review.

## Tasks
| ID | Task | Owner | Status | Dependency / acceptance |
|---|---|---|---|---|
| ML-001 | Private repository | Juraiz | Complete | Repository and main verified |
| ML-002 | Member repository access | All | In progress | Juraiz and Shamha access verified; Amandi still to verify own access |
| ML-003 | Repository foundation | Juraiz | In progress | Foundation tracking files verified on main; group review remains pending |
| ML-004 | Shared protocol | All; Juraiz coordinates | Planned | All review and approve settings before freeze |
| ML-005 | Shared data/training framework | Juraiz | Not started | Agreed interface; tests and smoke runs before freeze |
| ML-006A | E1 MLP | Juraiz | Not started | Three trainable layers; common pipeline; metrics and loss plots |
| ML-006B | E2 baseline CNN | Shamha | Planned | Can design now; common pipeline and three trainable layers; validate before E3/E4 |
| ML-007A | E4 width | Juraiz | Not started | Frozen baseline and protocol; three widths |
| ML-007B | E4 depth | Shamha | Not started | Frozen baseline and protocol; three depths |
| ML-007C | E3 regularisation | Amandi | Not started | Frozen baseline; independent dropout and augmentation |
| ML-008 | Report | All; Amandi integrates | Planned | Verified results, evidence ledger and 3,000-word limit |
| ML-009 | Final audit | All; Shamha coordinates code checks | Not started | Reviewed report, four executable notebooks and clean reproduction |

## Decisions and blockers
- Ownership approved by group as reported by Juraiz. Amandi temporarily unavailable; preserve her allocation and allow later protocol review.
- 2026-12-03: Shamha accepted the repository invitation; read/write permissions and foundation files on main verified. No implementation or training verification claimed.
- No experimental configuration frozen; see EXPERIMENT_PROTOCOL.md.
- Submission deadline, referencing style and individual grading mechanism unconfirmed.
- No training or implementation results verified.
- Next: Shamha reviews setup and designs CNN; Juraiz prepares shared framework after agreement on its interfaces; Amandi reviews protocol and prepares E3 when available.
- Status vocabulary: Not started, Planned, In progress, Implemented, Tested, Reviewed, Complete, Blocked.
