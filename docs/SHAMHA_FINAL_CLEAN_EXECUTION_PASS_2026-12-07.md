# Final clean-extracted code audit — 7 December 2026

**Technical result: PASS_CLEAN_EXTRACTED_EXECUTION.** This is evidence of successful technical verification of the exact guarded audit candidate below, not approval to submit. Owner: Shamha (packaging and reproducibility); group final report and submission approval separate.

## Archive identities
| Archive (uploaded Colab evidence) | Bytes | SHA-256 |
|---|---:|---|
| PUSL3123_Build_Evidence (1).zip | 1533 | a8651545a9ff4beedd29ac8bedbff9dcf90c0ffe02401bb239dbc979035a9004 |
| PUSL3123_Submission_Audit_Candidate (1).zip | 63376898 | a9b22b186169328dbbde4a713a48aaea8380a78b95657e2ab59eafa1ada7147c |
| PUSL3123_Final_Execution_Evidence (1).zip | 61252857 | fd8a546428893e2841db3be73f19a083e5eb0fd3711e330dcac104fc17e6eba8 |

Reviewed source commit `bc260b06f2d1df6dd2987a416aba49c629f8ae21`; 479 Git blobs, pinned tree inventory SHA-256 `9a1006ae5f436ec4d0a5ae02e56a0b8e56ff28f00ef4d8053bb862cce204ee00` recorded PASS by build. Builder zero readiness blockers. Acceptance hash unchanged. Exact original E1 (23 members) and E2 (25 members) independently verified. All three archive CRCs PASS. Package manifest 191/191, execution evidence manifest 284/284 verified. Package still records AUDIT_CANDIDATE_NOT_FOR_SUBMISSION; external audit records PASS and submission_approved=false.

## Clean installation and executions
User-provided Colab logs record fresh Python 3.13.18 CPU environment, torch 2.10.0+cpu, torchvision 0.25.0+cpu and all pinned requirements, pip check clean, isolated kernel smoke PASS. Shared pytest 69 passed in 27.83s, exit 0. No additional real-data training or official test inference.

| Exercise | Reproduce cells | Preflight cells | Reproduce / preflight outer hashes | Nested hashes | Numerical comparisons |
|---|---:|---:|---:|---:|---:|
| E1 | 7 | 7 | 13 / 17 | 0 | 33 |
| E2 | 15 | 15 | 15 / 27 | 0 | 66 |
| E3 | 31 | 31 | 90 / 17 | 87 | 81 |
| E4 | 6 | 6 | 15 / 52 | 0 | 198 |
| Total | 59 | 59 | 246 | 87 | 378 |

Independent readback verified all 118 sequentially executed cells, zero error outputs, exact source parity apart from intended MODE and E3 output path, all 333 output hashes, 378 original per-seed numerical comparisons, run-status records, original checkpoint inventories and the three corrected Git test blobs. All four notebook sources match the reviewed PR #54 versions. Compared to Shamha's first candidate, only README, package status and three corrected test fixtures differ. PR #57 fixed historical protocol fixture paths; PR #55 audit runner matches exact verified source. Evidence is saved runtime output, not a new reviewer-side execution or installation. Optional full formal GPU reproduction not repeated.

## Handover
Technical code audit complete for the exact archive above; do not rebuild from moving main merely to include this documentation. Preserve the original archives separately. Group confirms contribution statements, final PDF, and exact final deliverables before submission. Candidate remains labelled not approved. Any final approval/README/status-only packaging change requires explicit documented group decision, exact manifest regeneration and byte-equivalence check of all executable/evidence payloads against audited candidate; no change to models, tests, frozen protocol, notebooks or results. No final approval inferred. If any executable or substantive input changes, repeat the affected audit gates.
