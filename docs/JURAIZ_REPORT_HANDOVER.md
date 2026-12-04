# Juraiz — report and technical handover (4 December 2026)

## Status
Development evidence and drafts reviewed; E1 official test evaluation NOT RELEASED. No additional development training required. E4 width and combined integration review are complete; final group approval remains pending. This is an internal handover, not a declaration of final submission readiness.

| Deliverable | Source / status |
|---|---|
| E1 report | `docs/EXERCISE_1_REPORT_DRAFT.md`; 700-word budget, verified development content, pending test paragraph |
| E4 width report | `docs/EXERCISE_4_WIDTH_REPORT_DRAFT.md`; 300-word budget, three-width table and figure captions ready |
| E1 evaluation-only | PR #25 merged; four cells unchanged, 19 sources, 23 tests, 23 original hashes, three selection records, no data loaded |
| E4 verification | PR #20 merged; 46 original and 14 audit hashes, nine exact matched T4 restorations, three inspected PNGs |
| Formal E4 register | 18 records (nine width and nine depth), test fields blank |
| Combined notebook | PR #27 merged; both original-results and fresh CPU preflight passed; width review complete |
| E1 portable notebook | PR #30 merged; default results/fresh CPU preflight passed, original 23-file bundle verified |

## Report assembly
- Use E1 development table and original loss curve with caption; preserve the distinction between epoch training metrics and clean fixed-weight evaluation.
- Merge the width table with Shamha's six-condition table. Use matched width/depth panels, consistent axis scales and sample SD shading. W32 and D2 remain separate, independently trained conditions. Do not present them as six pooled replicates.
- Provisional introduction for group review (not assigned final text): This study investigates the effects of network architecture and regularisation on CIFAR-10 image classification. A multi-layer perceptron provides a baseline for comparison with a convolutional neural network. Independent dropout and data augmentation conditions assess generalisation, while controlled width and depth variations examine accuracy, training behaviour and computational complexity. Experiments use a common development partition, preprocessing and training budget with repeated seeds. Checkpoint selection uses validation accuracy rather than the official test partition. The analysis distinguishes predictive performance from parameter count and computational cost, and considers the limitations of the fixed partition and training budget.
- Amandi integrates the report; E2, E3 and depth drafts remain under their existing owners. Do not infer E3 results or write final conclusions before verified E3 and released baseline results.
- Final citation style and table/caption word-count convention require confirmation. Use the existing verified evidence ledger; the report-writing archive and actual assessment brief have since been supplied and reviewed; current requirements and gates are in `docs/ASSESSMENT_CONTRACT_AND_REPORT_AUDIT.md`. Provisional introduction is offered for group approval, not claimed as Amandi's work.

## Remaining decision gates
1. Amandi completes frozen E3 conditions and verifies selected checkpoints. Confirm actual separate release from all three members, binding exact checkpoint selections and frozen condition references. No test evaluation before release.
2. Juraiz runs the updated portable E1 notebook on main (PR #34) in matched T4 evaluate mode only after actual release; verify original and output hashes, per-seed test accuracy/loss, clean train–test gap, aggregate means/SD, and update the register and E1 report.
3. Combined E4 notebook is merged through PR #27 after saved results and fresh CPU preflight verification and width review. Amandi integrates `docs/EXERCISE_4_COMBINED_REPORT_DRAFT.md`; Shamha reviews depth and coordinates final four-notebook packaging; all members verify actual contributions.
4. Final audit: official test performance, figures and cross-references, 3,000-word limit, confirmed references, four executable notebooks, dependencies, final PDF/ZIP, group approval. No submission-readiness claim until these pass.

No new experiment, test release or alteration of historical results was performed by this documentation update.

Latest closure: E4 integration review and merge passed; no further width experiment required. Original E1 training and evaluation-only evidence preserved. See `docs/SUBMISSION_CLOSURE_CHECKLIST.md` for remaining examiner-facing notebook portability and test/report gates. Group-dependent work remains open.

Latest E1 portability closure: see `docs/JURAIZ_FINAL_HANDOVER.md`. Development results and report draft unchanged; no further individual development training or portability preflight required unless source/evidence changes. Original bundle delivered as a separate ZIP, not in GitHub; final team packaging and held-out evaluation remain open.
