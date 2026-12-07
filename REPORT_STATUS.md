# Report status
3,000 words excluding references and individual contributions. Contributions at start; exercises in order; conclusion and references at end. Content 60%, presentation 20%, code 20% per exercise.

| Section | Owner | Provisional words | Status |
|---|---|---:|---|
| Individual contributions | All | Excluded | Evidence recorded — member confirmation and final prose pending |
| Introduction | All | 100 | Provisional draft in `docs/JURAIZ_REPORT_HANDOVER.md` — group review pending |
| E1 MLP | Juraiz | 700 | Development draft reviewed; original results independently rechecked; portable notebook results/preflight merged; actual held-out paragraph pending release |
| E2 CNN | Shamha | 550 | Draft — development comparison, figures and regeneration verified; evaluation-only verification passed; actual test results, final word count and review pending |
| E3 regularisation | Amandi | 900 | In progress — formal training and validation comparison verified; notebook discussion prepared; final test comparison, group acceptance and report integration pending |
| E2 CNN | Shamha | 550 | Draft — verified matched E1/E2 official comparison available; default replay and synthetic preflight passed; final prose, word count, citations and review pending |
| E3 regularisation | Amandi | 900 | Planned — conditions frozen; implementation and results pending |
| E4 width | Juraiz | 300 | Reviewed and integrated into combined E4 draft; verified table and matched figures available; group approval pending |
| E4 depth | Shamha | 300 | Verified and included in combined E4 draft for owner/group review; matched figures available |
| Conclusion | All | 150 | Planned |
| References | All | Excluded | Verified source ledger and provisional citations — style and final cross-check pending |

Amandi coordinates integration. Each member writes and verifies their own sections. Use verified results and literature; do not draft findings from hypothetical results. Use British English. Confirm required referencing style. Record figures and citations with evidence locations before final audit.

E1 report evidence plan: `docs/EXERCISE_1_FINAL_HANDOVER.md` on PR #9. Provisional allocation: method/architecture 200, results 170, analysis/limitations 330 words. Use only verified final-run outputs for final findings; no test results yet.

E2 pilot evidence: `results/pilots/E2_CNN/20261203T141913366910Z-4e5dce29/`; executed notebook `notebooks/Exercise_2_CNN_Pilot.ipynb`. Compare pilot curves for protocol decisions only. Pilot evidence only; subsequent approved repeated-seed training is recorded below.

E2 final evidence plan: `notebooks/Exercise_2_CNN_Final.ipynb` (PR #11). Provisional allocation: architecture/method 150, matched results 150, critical comparison/limitations 250 words. Use verified final clean training/test accuracy, loss curves, parameters, mean and sample SD and generalisation gaps; preflight is not experiment evidence.

- E1: approved repeated-seed training verified (PR #10, run 20261203T191855404613Z); use `results/training/E1_MLP/20261203T191855404613Z/` on main (merged PR #10) for validation-only analysis. Held-out accuracy and final train-test gap pending; do not present validation accuracy as test accuracy.

- E2: approved repeated-seed training verified (PR #12, run 20261203T192959262391Z); use `results/training/E2_CNN/20261203T192959262391Z/` for validation-only analysis and matched learning curves. Test accuracy and train–test gaps are not yet available.

Follow-up: both approved baseline training runs verified; six seed records in `results/training/verified_baseline_runs.csv`. Final test metrics remain pending. E3/E4 definitions frozen; formal runs pending. Four new literature entries covering CNN feature learning, dropout, augmentation, and depth/optimisation are in the ledger. Confirm referencing style and deadline through DLE/module leader; not specified in provided brief.

E2 closure: `docs/EXERCISE_2_REPORT_DRAFT.md`, `docs/EXERCISE_2_CLOSURE.md`, `results/comparison/E1_E2/`; regenerate comparison via `scripts/compare_baselines.py`. All test fields pending, no substitution with validation. Verify-only wrapper passed 23 tests and original evidence checks; comparison figures and regeneration verified; release only after group agreement, then complete test comparison and final submission notebook.

E1 figure evidence: original train_loss.png and train_accuracy.png in the private run folder, 2160 × 1320 pixels at ~300 dpi, inspected visually and trends cross-checked with original epoch CSV. Report captions must distinguish epoch-wise training accuracy/loss from selected-checkpoint clean training metrics, explain mean ± sample SD over n=3, and use matched axes with E2. No final PDF figure integration assessed yet.
- E1 independent checkpoint restoration: verified all three validation and clean training accuracies/losses exactly; PR #17 saved execution `64ce1b7750b68b1f1271005bb80d8d1a0f5e42c7`; nine audit artefact hashes matched. Final held-out evaluation pending.

## Report working records
- [E1 draft](docs/EXERCISE_1_REPORT_DRAFT.md); [E2 draft](docs/EXERCISE_2_REPORT_DRAFT.md) retained unchanged. Both use verified development evidence and explicitly marked pending test paragraphs.
- [Report workspace](docs/REPORT_WORKSPACE.md) maps actual brief requirements, word budget, owners, decisions and quality gates.
- [Report claim map](docs/REPORT_CLAIM_MAP.md) links empirical claims to results and literature. Keep source access levels and pending claims explicit.
- E1 restoration closure: results/validation/E1_MLP_checkpoint/20261204T040418529850Z-e90f7488/VERIFICATION.md.

- Condition freeze: `docs/E3_E4_CONFIGURATION_FREEZE.md`; approved E3/E4 configs in `configs/`. Report paired seed changes, sample SD, and E4 parameter counts, duration and theoretical MACs; do not draft results before verification. Official test release remains separate.

- E4 depth evidence: `results/training/E4_DEPTH/20261204T062554392727Z-e69f8cb3/VERIFICATION.md`, exact selected/epoch/aggregate/paired CSVs, original SHA-256 manifest, and `docs/EXERCISE_4_DEPTH_REPORT_DRAFT.md`. Three original PNGs inspected; all six PNG/SVG hashes match. Selected validation means 71.68/73.60/74.83% across three seeds, paired gains 1.92/3.15 pp, increasing train–validation gap and complexity. Report selected checkpoint vs epoch-ten measures separately. No official test performance required or reported. Verify final placement/word-count convention and coordinate with width.

- E4 width evidence: `results/training/E4_WIDTH/20261204T053754745235Z/VERIFICATION.md`, five CSVs, `results/validation/E4_WIDTH_checkpoint/20261204T081055992082Z-30c272b6/restoration.csv` and `docs/EXERCISE_4_WIDTH_REPORT_DRAFT.md`. Mean selected validation 68.66/71.68/72.80%, paired W64–W32 gain 1.12 ± 0.58 pp. Epoch-ten training loss 0.764/0.530/0.393; mean validation loss minima epochs 10/8/6. Three original figures inspected; caption to define sample SD (n=3). All nine checkpoints reproduced exactly on matched T4. No E4 test metrics. Final placement, reference style and group approval pending.

- Juraiz report handover: `docs/JURAIZ_REPORT_HANDOVER.md`. E1 held-out verification-only passed and PR #25 merged; no test data loaded. E1 final test paragraph remains blocked by separate group release. Width table/captions are integration-ready. Reference style, deadline, table/caption counting and final PDF placement remain unconfirmed. No changes to E2, E3 or depth owner drafts.

- E4 integration: PR #23 plan merged; `notebooks/Exercise_4_Width_and_Depth.ipynb` implemented with embedded original width/depth CSVs, combined six-condition summary and matched training-loss/validation-accuracy panels. Static input/metric checks passed. Execute and visually verify new derived figures before report use; retain both original drafts and figures. Combined 600-word provisional allocation and final captions/word count/group review pending. No new empirical results or official test metrics claimed.

- Combined E4 saved execution verification (2026-12-04): default results and synthetic preflight notebooks committed in `validation/Exercise_4_Results_Verified.ipynb` and `validation/Exercise_4_Preflight_Verified.ipynb`. Both six-cell executions completed with unchanged code except MODE; default reproduced 18 selected and 180 epoch rows, preflight passed 36 tests and six smoke checks. Three embedded figures per notebook are present; independent exported figure/manifest verification and fresh preflight kernel confirmation pending. Formal report must use original results, not synthetic metrics.

- Combined E4 export follow-up (2026-12-04): 15/15 results and 52/52 synthetic preflight manifest entries match Drive SHA-256 metadata. All six downloaded PNGs also hash-match and were visually inspected. Formal comparison plots have matched width/depth scales and explicit sample SD (n=3); synthetic plots explicitly labelled not formal results (n=2). Use only formal results figures in report; final PDF placement still pending. Evidence: https://drive.google.com/drive/folders/1TjqEO7Jrzr9MmD3T6uWkJw9JwC5fDrno.

- 2026-12-04: Fresh combined E4 preflight closure: `validation/Exercise_4_Preflight_Fresh_Verified.ipynb` (blob `b456efa4304e969a90d826a8556008a9d0810cc8`), six execution counters 1–6, code identical except MODE and assignment whitespace, no errors. 36/36 tests in 3.21 s, six architecture smoke checks and 12 synthetic runs/24 epochs; status complete, 60 aggregates, eight paired and 20 paired summaries. CPU torch 2.14.1+cpu/torchvision 0.29.1+cpu; no official test evaluation. New run `preflight_20261204T134138217898Z-880a5dbc` at [Drive](https://drive.google.com/drive/folders/1-xUJUgPmQ49zJdBaju5YUt4NZ1XpNgAf): all 52 manifest-listed checksums exactly match independent provider SHA-256 metadata; manifest, status, environment and changed training-loss PNG downloaded and raw hashes matched. Other two PNGs have identical hashes to prior visually checked preflight; changed training-loss figure visually checked. Earlier Invalid mode and kernel guard errors resolved by correct MODE and fresh runtime. Original formal evidence preserved. Runtime and exported evidence gate passed; Juraiz integration review, merge, final ZIP and separate full GPU reproduction decision pending.

- Current E4 integration: PR #27 merged, runtime evidence gates and width review passed; `docs/EXERCISE_4_COMBINED_REPORT_DRAFT.md` combines both owner drafts into a provisional 600-word allocation, one six-condition table and captions for the two matched panels and optional selected-validation plot. Retain original owner drafts as evidence. Amandi integrates into the final report; Shamha reviews depth interpretation; group approves. Only original formal results (not synthetic preflight) may enter the report. Actual E1–E3 test results and E3 findings remain blocked; no final conclusion yet. See `docs/SUBMISSION_CLOSURE_CHECKLIST.md`.

- Brief and report-writing guidance rechecked from actual supplied files on 4 December 2026. E1 method rationale refined; combined E4 section reviewed against all seven requirements. See `docs/ASSESSMENT_CONTRACT_AND_REPORT_AUDIT.md`. Word-limit exclusions confirmed (references and contributions only); provisionally count tables/captions and headings. Final E1–E3 test findings, E3 implementation, final report assembly and portable code remain outstanding. The rubric header says COMP2000, despite the PUSL3123 filename; confirm through DLE/module leader without silently treating that header as a different assessment.

- E1 portability closure: PR #30 merged, original aggregate metrics and checkpoint bundle independently verified. E1 development findings unchanged; retain original formal plots/metrics and exclude synthetic values. Pending official test paragraph and final group approval; see `docs/EXERCISE_1_PORTABLE_HANDOVER.md` and `docs/JURAIZ_FINAL_HANDOVER.md`.


### E2/E4 verification handover — 2026-12-04
E2 original MLP/CNN comparison reproduced (250 cells checked); original results and existing development draft unchanged. E4 depth numerical claims cross-checked against original aggregate, paired and epoch CSVs. Do not present validation accuracy as test accuracy. Official test results, final held-out interpretation and integrated report approval remain pending. See `docs/EXERCISE_2_PORTABLE_HANDOVER.md`.

### Corrective audit — 2026-12-04
E1/E2/E4 original formal numerical checks (292 across 24 runs and 240 epochs) passed. E2 draft 511 inclusive tokens against 550 provisional words (working placeholders included, separate notes excluded). E1 705/700, combined E4 596/600 by same provisional counting convention. Reduce duplicated shared settings and figures during integration; retain room for verified test interpretation and actual captions. No new findings or references claimed. E3 and released test data remain pending.

### E3 report preparation — 2026-12-05
- Development record: `docs/EXERCISE_3_DEVELOPMENT.md`. Frozen conditions and synthetic checks support method preparation only. Formal execution details must be reconciled with actual run evidence before finalising methods.
- Provisional 900 words: method 250, results 250, critical discussion 400. Compare unchanged E2 baseline with independent dropout and augmentation. Use selected-checkpoint clean training and released test accuracy (mean ± sample SD, n=3), train–test gap in percentage points, paired seed changes and matched learning curves. Explain limited benefits or reduced training accuracy where supported; do not infer statistical significance from three seeds.
- Formal E3 results and figures are not yet available. Do not use synthetic metrics, substitute validation for test accuracy, or draft empirical conclusions in advance. Existing E3-S01/E3-S02 literature ledger entries retained; broader claims and bibliographic details require source verification during report research.
- Shared Google Docs report access reported unavailable by Amandi. Group to confirm document location and edit permissions. Do not create a competing report. Existing owner drafts and word allocations retained. No assessed E3 draft or completed report integration claimed.

## E3 current report evidence — 2026-12-06

| Condition | Clean training mean (%) | Validation mean (%) | Train–validation gap (pp) | Validation loss |
|---|---:|---:|---:|---:|
| Baseline CNN | 83.38 | 71.68 | 11.70 | 0.8586 |
| Dropout | 79.17 | 73.14 | 6.03 | 0.7825 |
| Augmentation | 74.01 | 71.93 | 2.07 | 0.8001 |

Three seeds per condition; all 60,362 trainable parameters. Use `results/analysis/E3_REGULARISATION/validation_comparison/` (prepared, remote placement unverified) and the updated notebook figures. Report mean and sample SD, distinguish clean training from online training and validation from test. Dropout validation gain +1.46 pp; augmentation +0.25 pp. Smaller gap alone does not prove better generalisation; fixed training budget is a plausible limitation, not established causation. Official test comparison remains pending group acceptance of the preserved E3 evaluation and actual E2 test results. Do not publish pending test values as approved findings. Amandi to finalise 900-word section, confirm shared report access, check citations, captions and word count, and obtain group review.
### 2026-12-06 — held-out results dependencies
Group approval for remaining original E1/E2 test evaluations reported by Juraiz; integration and execution pending. E3 formal six-run training completed according to PR #36 verification; E3 test export preserved but original release check failed, and final acceptance awaits full-precision restoration evidence and no-test-driven-change confirmation. Shamha supplies verified original E2 per-seed/aggregate test accuracy and clean train–test gaps to Amandi; Juraiz supplies E1. No hypothetical or substituted test results.

### E2 official-results update — 2026-12-06
E2 mean test accuracy 71.33 ± 0.48%, clean train–test gap 12.05 ± 2.45 pp and test loss 0.8821 ± 0.0096 verified; report draft updated with actual CNN results. Amandi reuses the per-seed results in E3. E1 official metrics and E3 separate acceptance remain pending; no final comparison or conclusion claimed. See `docs/EXERCISE_2_OFFICIAL_RESULTS_HANDOVER.md`.

### 2026-12-06 — E1 report finalised
`docs/EXERCISE_1_REPORT_DRAFT.md` now contains verified training 73.46 ± 3.84%, validation 52.83 ± 0.48%, test 52.47 ± 0.31%, test loss 1.518 ± 0.074 and paired train–test gap 21.00 ± 4.10 pp. Approximately 591 whitespace-delimited words inclusive of table and headings, plus caption (~622 total by this provisional convention). Ready for Amandi's integration; references and final PDF word count/layout remain to be audited. Do not repeat test inference.

### 2026-12-07 — E2 matched official comparison ready
PR #43 reproduces the verified E1/E2 official CSV evidence: test accuracy 52.47 ± 0.31% versus 71.33 ± 0.48%, paired CNN advantage 18.87 ± 0.19 pp; clean train–test gaps 21.00 ± 4.10 versus 12.05 ± 2.45 pp. All ± sample SD, n=3. Use original full-precision CSVs and paired results, not synthetic outputs. E4 depth report evidence unchanged; owner review and final PDF remain pending.

### 2026-12-07 — E3 integration status
PR #36 merged source and evidence, not approval of the original early E3 test evaluation. E3 comparative tables and graphs are available in the repository, but E3 held-out register fields remain blank. Keep master report E3 test findings pending until the documented acceptance and restoration review are complete. Final report and ZIP approval remain open.

### Master report integration — 6 December 2026
The native [group master draft](https://docs.google.com/document/d/1WyW9oKHVKKb38NLxEsfi2-CPtN8g7ii0Reey0j7s6iU/edit) is created in Juraiz's personal Drive project folder. Integrated verified E1/E2 test results and E4 development analyses, E3 verified development results only (original test evidence awaits acceptance). Three native tables and three data-derived figures (matched E1/E2 loss curves, E3 development generalisation gaps, E4 accuracy–parameter trade-off). Readback and draft PDF render checked. Amandi owns E3 completion and final integration; all members confirm contribution statements; final citation style, word count, page flow, and PDF/ZIP audit remain pending. No sharing permissions changed. Do not create competing master reports.

### 2026-12-07 — verified E1 notebook and E3 restoration
E1 final default replay matches official report accuracy/gap/loss, no new inference. E3 recorded full-precision restoration evidence passes independent export checks; final test reporting acceptance and explicit member confirmation remain pending. See `docs/JURAIZ_FINAL_VERIFICATION_2026-12-07.md`.

- 2026-12-07: Group acceptance decision for existing E3 test results reported by Juraiz; restoration verification passed. Hold final E3 test integration until Amandi explicitly confirms no test-driven changes, per the existing decision. See [decision record](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/36#issuecomment-7471691903).

### 2026-12-07 — E3 existing results accepted for reporting
Group decision and Amandi's no-test-driven-change confirmation reported by Juraiz; technical evidence verified. Use `results/analysis/E3_REGULARISATION/final_comparison/` and `docs/E3_EXISTING_TEST_ACCEPTANCE_2026-12-07.md` for the accepted comparison. Baseline/dropout/augmentation test accuracy 71.33 ± 0.48 / 72.98 ± 0.19 / 72.38 ± 0.51%; paired gaps 12.05 ± 2.45 / 6.19 ± 0.19 / 1.63 ± 0.59 pp. Explicitly disclose original deviation, not retrospective approval. Amandi finalises E3 prose/figures and group report; final audit pending.

### 2026-12-07 — Master report polishing and figure audit
- Juraiz requested revision of the existing Google Docs master; review/develop/audit modes of coursework-report-writing skill applied to PUSL3123. All four exercise sections and accepted results retained. Corrected E4 cross-references and British English, verified seven bibliography entries (corrected NeurIPS paper URL), removed internal editorial notes, standardised table and heading styles, and strengthened E3 discussion with observed training durations (199.65 s augmentation, 138.15 s baseline, 131.18 s dropout). E3 deviation and later acceptance explicitly retained.
- Five figures regenerated from original CSVs: E1/E2 training and validation epoch losses; E3 clean training/validation/test accuracy and train–test gap; E4 selected validation accuracy vs parameters and matched width/depth training loss, validation loss and validation accuracy curves. All means and sample SD across three seeds; matched axes within comparable panels. No simulated or new experimental results. Inputs: original epoch CSVs in results/training/E1_MLP, E2_CNN, E4_WIDTH, E4_DEPTH; results/analysis/E3_REGULARISATION/final_comparison/aggregate_results.csv; experiment_results.csv (30 formal rows). Existing notebook/source code and audited ZIP unchanged.
- Native readback: 2,963 whitespace-delimited words from Introduction through Conclusion, including table cells/headings/captions; 4 native tables, 5 inline figures and 7 distinct references; editorial record absent. Exported nine-page PDF rendered and inspected; complete tables/captions and intact conclusion. Review PDF SHA-256 `6532f9be704dfdb8fdd17769c274a47adfcca639bcbca8cbbb438ada69661799`. Final member contribution confirmation, module citation-style/deadline confirmation and approval of exact PDF/ZIP remain pending. Provisional word count, not official institutional count; no new training or inference.

### 2026-12-07 — Group review and approval reported
Juraiz reports that all group members reviewed and approved the submission, and requested final source-code finalisation. Record the approval as reported; do not infer a new PDF export, independent member attestation or actual submission portal upload. The source-code release is documented separately in `docs/FINAL_SUBMISSION_RELEASE.md`.
