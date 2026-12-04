# Report workspace — PUSL3123, 4 December 2026

Internal working record. Rechecked against the supplied six-page `PUSL3123_Assessment_Brief 26-27.pdf` (PDF pp.3–6; printed pp.4–6 and final unnumbered Table 3). See `docs/ASSESSMENT_CONTRACT_AND_REPORT_AUDIT.md` for precise locators, remaining gaps and document fingerprints. Final PDF: 3,000 words excluding individual contributions and references; contributions first, exercises in order, conclusion and references. ZIP: four appropriately named executable exercise notebooks, dependencies and reproduction instructions. Per exercise: report content 60%, presentation 20%, code 20%. Highest published band begins at 70%; no grade guarantee. Confirm deadline and reference style through DLE/module leader.

## Research question
How do convolution, independent regularisation, and controlled changes in CNN width and depth affect classification performance, generalisation and complexity on the fixed CIFAR-10 partition?

## Rubric and argument map

| Section / owner | Words | Brief requirement | Evidence / current status | Next |
|---|---:|---|---|---|
| Introduction / all | 100 | Bounded aim and scope | Provisional introduction in `docs/JURAIZ_REPORT_HANDOVER.md` | Group review and integration |
| E1 / Juraiz | 700 | p.4: 3 trainable layers, activations/loss/optimiser, preprocessing, train/test performance, loss curves | Development draft and selected metrics reviewed; matched checkpoint restoration and verify-only passed | Released test paragraph, owner/group approval |
| E2 / Shamha | 550 | p.4: 3 trainable layers, matched settings, accuracy/loss/parameter comparison and convolutional feature learning | Existing E2 draft; verified comparison and restoration | Test comparison, owner review |
| E3 / Amandi | 900 | p.5: independent dropout and augmentation versus unchanged CNN, train/test gaps, comparisons and critical discussion | Baseline verified; conditions frozen | Confirm access, implement, run, evaluate and write |
| E4 width / Juraiz | 300 | p.5: three increasing widths, validation accuracy, training loss, parameters, graph and analysis | Nine formal runs and exact T4 restorations; included in combined draft and merged notebook | Group review and final ZIP/PDF |
| E4 depth / Shamha | 300 | p.5: three depths, all six labelled variations and matching controls | Nine approved runs verified; included in combined draft and merged notebook | Owner/group review and final ZIP/PDF |
| Conclusion / all | 150 | p.5: synthesis of all findings | Pending remaining results | Draw only supported conclusions |
| Contributions / all | Excluded | p.5: actual individual work at start | CONTRIBUTIONS.md | Member confirmation |
| References / all | Excluded | Relevant references | evidence-ledger.csv and REPORT_CLAIM_MAP.md | Confirm style, verify in-text/reference match |

Total budget: 3,000 words. The brief explicitly excludes references and individual contributions only. Conservatively count headings, table text and captions in the main-body budget until the module leader clarifies the convention; reallocate between sections if necessary.

## Frozen condition definitions — development training only
- E3: unchanged E2 reference, dropout-only p=0.5 after flattening/before classifier; augmentation-only RandomCrop(32, padding=4) and RandomHorizontalFlip(p=0.5) before tensor conversion and training-fitted normalisation. Training only. No benefit presumed.
- E4: widths [16,32], [32,64], [64,128]; depths 2/3/4 convolutions plus classifier, extra 64→64 conv/ReLU before second pool; exactly two pools and fixed depth classifier input. Same split and remaining common settings. Six separately trained labels × three seeds × ten epochs approved as conservative policy; no baseline reuse without documented clarification/amendment. See docs/E3_E4_CONFIGURATION_FREEZE.md.
- Official test remains locked until conditions frozen and group release recorded. E4 requires validation rather than test. E1–E3 official test results must not be inferred from validation.

## Quality gates

| Gate | Status | Evidence / correction |
|---|---|---|
| E1/E2 layer counts, common split, matched settings | PASS | Frozen source and verified approved runs |
| Development results/figures | PASS | E1 figure inspection; PR #18 comparison and regeneration |
| Checkpoint reproduction | PASS | PRs #15 and #17 |
| E3/E4 condition definitions | PASS | Group agreement recorded; configs frozen |
| E4 depth formal results | PASS | PR #22: 50 raw hashes, 677 metric checks, nine strict CPU loads, figures verified |
| E4 width formal results | PASS | PR #20: 46 original hashes, 9 exact restorations, 14 audit hashes and three figures |
| E4 combined notebook | PASS (results and fresh CPU preflight) | PR #27 merged; 36 tests, 12 synthetic runs; full integrated GPU reproduction and final ZIP not checked |
| E3 formal results | NOT CHECKED | Implement, preflight and execute before reporting |
| E1/E2 evaluation-only guards | PASS | PRs #18 and #25; no test data loaded |
| E1–E3 held-out performance | NOT CHECKED | Separate group release then evaluate saved checkpoints |
| Isolated CPU installation | PASS at command-exit level | Capture complete resolved dependency and pytest logs during final reproduction |
| Report citation/argument audit | In progress | Verified literature ledger and empirical claim map; final test paragraphs pending |
| Final ZIP and PDF | NOT CHECKED | Clean execution, word count, visual checks and team approval |

## Handover
Juraiz: review E1 and width drafts, prepare guarded held-out evaluation and coordinate combined E4 notebook. Shamha: retain verified E2 draft and depth analysis; coordinate combined E4 notebook with Juraiz. Amandi: verify access, implement frozen independent regularisation conditions and coordinate report integration. All: authorise held-out evaluation separately and confirm contributions. No further baseline training is needed.

## E4 integration implementation update
Both owner experiments and combined E4 notebook are merged (PR #27). Original-results mode, fresh CPU synthetic preflight, derived figure inspection and output checksums passed; integration review rechecked original width inputs and preserved register. Combined draft: docs/EXERCISE_4_COMBINED_REPORT_DRAFT.md. Full integrated GPU reproduction, final ZIP/PDF and group approval remain NOT CHECKED. See docs/EXERCISE_4_INTEGRATION_PLAN.md and docs/SUBMISSION_CLOSURE_CHECKLIST.md.

## E1 portability closure
PR #30 merged; original results and fresh CPU preflight passed from saved execution evidence. Independently downloaded original 23-file bundle matches every prior T4 audit SHA-256 and strict CPU checkpoint loads. Original development metrics unchanged. Exact temporary Colab exported bytes not independently audited; include persistent output manifests in final clean ZIP audit. Official test paragraph still blocked by separate release. See docs/JURAIZ_FINAL_HANDOVER.md.
