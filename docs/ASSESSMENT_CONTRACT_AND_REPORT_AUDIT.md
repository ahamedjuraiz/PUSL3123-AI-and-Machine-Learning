# Assessment contract and report audit — PUSL3123, 4 December 2026

## Source intake

- Supplied file: `PUSL3123_Assessment_Brief 26-27.pdf`, six PDF pages; SHA-256 `c60ebc8b02852870aab996e012c9114f4d67c441603fe648707b37e3a8054bfe`. All pages extracted and read; final landscape rubric visually inspected.
- Supplied report-writing archive version 1.0.0, SHA-256 `5d5eb966ac8bb60f51a702321fc9f9454721a2ffaabd41d72ef8c4649757cced`. Read main guidance, research/evidence, analysis/writing, quality gates, source register and workspace/ledger templates; adapted REVIEW/AUDIT to this brief, not the PUSL3205 profile. The methodology is not technical literature for the report.
- File begins at printed p.2, not an assessment cover sheet. Final Table 3 header reads COMP2000 – Assessment 1 although the supplied filename and project identify PUSL3123. Rubric content fits these exercises and its caption says it applies to each exercise; apply provisionally while confirming the header/version with the module leader. No specific deadline, exact citation variant, fixed filename pattern, individual mark calculation or table/caption counting convention is stated in these pages. Follow actual confirmed module-leader amendments and attribute external sources correctly.

## Mandatory assessment contract

| Requirement | Actual locator | Acceptance |
|---|---|---|
| Dataset, official partition and no test leakage | PDF p.3 / printed p.4 | torchvision CIFAR10; 50k development partition, 10k test held separate from training, tuning and model selection; group validation derived only from development |
| E1 MLP (13 marks), requirements 1–5 | PDF p.3 / printed p.4 | Three trainable layers, suitable activation/loss/optimiser, PyTorch preprocessing/training/evaluation, training/test results and train/validation loss plots |
| E2 CNN (10 marks), requirements 1–5 | PDF p.3 / printed p.4 | Three trainable layers, same partitions/comparable conditions, accuracy/loss/parameter comparison, explanation of convolutional feature learning |
| E3 regularisation (17 marks), requirements 1–5 | PDF pp.3–4 / printed pp.4–5 | Dropout and augmentation independently against unchanged E2, consistent partitions/settings, training/test accuracy and gap, comparative visuals, critical analysis |
| E4 width/depth (10 marks), requirements 1–7 | PDF p.4 / printed p.5 | Three increasing widths, three depths, all six, controlled split/settings, validation accuracy/training loss/parameter counts, graphs, complexity/accuracy/training/overfitting discussion |
| Report | PDF p.4 / printed p.5 | Single PDF, 3,000 words, contributions at start, four labelled exercises in order, conclusion/references; exclusions references and contributions only |
| Source ZIP and DLE | PDF p.5 / printed p.6 | Separate appropriately exercise-numbered notebooks for each exercise; dataset preparation, model, training, evaluation; organised/commented/executable, dependencies and reproducibility instructions; report consistent with code |
| Quality criteria | PDF pp.1–2 / printed pp.2–3 and final PDF p.6 Table 3 | Functionality, efficiency, readability, documentation and retained working; rubric report content 60%, presentation 20%, code 20% per exercise; highest published band 70%+ |

## Criterion review against current evidence

PASS denotes verified evidence at the stated scope, not a final grade. FAIL denotes an unmet mandatory submission requirement at this point. NOT CHECKED means verification remains outstanding.

| Criterion | Status | Evidence and remaining action |
|---|---|---|
| E1 req.1 | PASS | Three linear layers; 1,707,274 parameters, original executed notebook and tests |
| E1 req.2 | PASS | ReLU, cross-entropy on logits, Adam, fixed settings; rationale refined in E1 draft |
| E1 req.3 | PASS (historical execution) | Verified training, preprocessing and selected checkpoint restoration; final portable notebook not checked |
| E1 req.4 | FAIL (incomplete) | 73.46 ± 3.84% clean training accuracy; actual official test performance absent; release then evaluate original checkpoints |
| E1 req.5 | PASS (original evidence) | Training and validation loss curve verified; final PDF placement not checked |
| E2 req.1–3 | PASS (development) | Three trainable layers, same exact split and comparable settings; verified original training/restoration |
| E2 req.4–5 | PASS (development comparison); final test comparison pending | Matched accuracy, loss and parameters; E2 draft explains locality/sharing. Actual test comparison pending, not a substitute for validation |
| E3 req.1–2 | NOT CHECKED (formal execution) | Frozen independent conditions and baseline; Amandi must implement/verify |
| E3 req.3–5 | FAIL (incomplete) | No verified regularisation test metrics, table or empirical critical findings yet; obtain actual results |
| E4 req.1–4 | PASS | All six labels separately trained, shared split/controls; PRs #20/#22/#27 |
| E4 req.5–6 | PASS (original results and generated figures) | Six-row table, selected validation, epoch-ten training loss and parameter counts; matched training-loss/accuracy curves and selected-accuracy comparison |
| E4 req.7 | PASS (draft coverage) | Combined draft compares accuracy, MACs/parameters, duration, gaps, loss divergence and limitations; group approval pending |
| Report format and presentation | NOT CHECKED | Final PDF not assembled; captions and table ready, final count/layout/references not verified |
| Source code deliverable | NOT CHECKED | E4 and E1 results/preflight passed; E1 original portable checkpoint bundle verified; E2/E3 portable versions, E3 results, final extracted ZIP and dependencies still required |
| Integrity / group approval | NOT CHECKED | No held-out release or fabricated metrics; confirm actual member contributions, required source attribution and group decision before submission |

## Word budget and writing review

Provisional 100 introduction / 700 E1 / 550 E2 / 900 E3 / 600 E4 / 150 conclusion = 3,000. For this check a deterministic Unicode token count uses sequences of letters/numbers with internal decimal punctuation/hyphen/apostrophe/slash; prose excludes headings, table rows, table caption lines and working instructions; inclusive draft count includes headings/tables and pending markers before the figure notes. E1 now 538 prose tokens (705 inclusive draft tokens); E4 501 prose tokens (596 inclusive draft tokens). Neither is a final word count: actual test prose, actual captions, final formatting and agreed word-count conventions can change totals. Count all main-body captions, table text and headings conservatively because the brief names only references and contributions as exclusions. Trim repetition or rebalance sections after all findings, not critical analysis. Final conclusion must synthesise observed E1–E4 findings, not introduce predictions.

Highest-band review: verified development work supports rigorous comparisons and critical interpretation; final content cannot meet all exercises until E3 and official test requirements are completed. Presentation requires precise, legible figures integrated into the PDF. Code requires robust, readable, documented and reproducible final submission; saved original executions alone do not validate the final ZIP. No mark estimate or readiness claim.

## Next actions

1. Juraiz: retain E1 development and E4 original evidence; portable E1 workflow and original local bundle verified; after actual separate release, evaluate existing selected checkpoints and update report/registry.
2. Shamha: E2 portable workflow and released evaluation, final E4 packaging/reproduction decision, final clean ZIP audit.
3. Amandi: E3 six formal runs and release-bound evaluation, integrate report, actual conclusion and references.
4. All: verify DLE/module leader details, version/header discrepancy, contributions and final deliverables. See submission closure checklist.

No new experiments, test evaluation, external literature retrieval or final PDF/ZIP execution performed in this review.

## E1 closure update
PR #30 default results and fresh CPU preflight verified from saved outputs; raw original 23-file bundle rehashed, all three checkpoints strictly loaded on CPU and seven aggregates recalculated. E1 requirement 3 portable development workflow now PASS at tested scope, not final code deliverable. E1 requirement 4 remains FAIL (incomplete), awaiting actual test performance. Final report metrics, layout and word count unchanged/pending; final extracted ZIP audit remains NOT CHECKED. No new test or formal training execution.

## E2 closure and corrective audit update

E2 portable development results and preflight merged through PR #32, original 25-file bundle and three strict CPU checkpoint loads verified. Updated baseline guard and portable E1/E2 notebook development modes passed local regression on the correction branch; integration pending. The source-code deliverable remains NOT CHECKED until E3, released results and final extracted ZIP checks pass. Existing formal results unchanged. Draft inclusive counts E1 705, E2 511, E4 596 include working placeholders but exclude separate figure notes; reallocate and count actual captions/tables after release. No final grade prediction.
