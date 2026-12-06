# Submission closure checklist — 4 December 2026

Current working audit after PR #27 merge. This is not a submission declaration. The original six-page assessment brief and report-writing guidance were subsequently supplied and read on 4 December 2026. Requirements verified in `docs/ASSESSMENT_CONTRACT_AND_REPORT_AUDIT.md`; unresolved module-leader details remain open.

| Gate | Status | Owner / next action |
|---|---|---|
| Shared frozen protocol, split, preprocessing, baseline development evidence | PASS | Preserve immutable source and original run evidence |
| E4 six-condition formal experiments and merged combined notebook | PASS (results mode and fresh CPU preflight) | Shamha coordinates package; Juraiz width review done |
| E4 combined report section | Draft ready for group review | Amandi integrates; Shamha reviews depth |
| E3 development | NOT CHECKED | Amandi confirms access, implements both frozen conditions independently and completes six runs; verify selected checkpoint hashes and results |
| Official held-out release | BLOCKED | All three members explicitly approve after frozen condition/checkpoint evidence; record actual release, no invented authorisation |
| E1–E3 official test performance | NOT CHECKED | Owners use approved selected checkpoints only; 10,000 test images per seed, no retraining or tuning; audit and register |
| E1 portable notebook and original checkpoint bundle | PASS (development results/preflight and bundle) | PR #30 merged; 23/23 raw originals and three strict CPU loads verified. Final test import/clean package pending. |
| E2 portable examiner-facing notebook and original checkpoint bundle | PASS (development modes and bundle) | PR #32 merged; corrected guard merged (PR #34); released results and final clean package pending |
| E3 portable examiner-facing notebook | NOT CHECKED | Amandi; implementation and formal evidence pending |
| Four-notebook final ZIP | NOT CHECKED | Shamha coordinates clean extracted-directory execution, dependency capture, packaging and README |
| Final report PDF | NOT CHECKED | Amandi integrates actual results; all verify captions, references, word count and layout |
| Contribution statements and final group approval | NOT CHECKED | Each member confirms genuine contributions; all approve final submission |

## Concrete portability finding

The historical `notebooks/Exercise_1_MLP_Final.ipynb` and `notebooks/Exercise_2_CNN_Final.ipynb` currently default to `MODE = "train"` and contain Colab Drive mounting. They are verified historical training evidence, not yet final examiner-facing notebooks. Do not overwrite their saved outputs. E1 separate portable candidate is now merged and verified in results and fresh CPU preflight modes (PR #30); its original checkpoint bundle is prepared and delivered separately. E2 portable candidate is merged through PR #32; the E3 portable notebook remains pending. Integrate actual held-out results into final notebook evidence only after release; use the updated portable baseline evaluation modes for the original selected checkpoints, with the merged PR #34 guard; never execute archival evaluation-only notebooks. Do not enable the historical E1 `final` mode to retrain and evaluate a new model in place of the original checkpoints. The final notebooks must include actual training/evaluation logic and reproducible results, not just CSV replay. For optional fresh reproduction use distinct output folders; preserve original results and clearly label deviations. No full integrated E4 GPU reproduction is claimed. The supplied brief requires executable and reproducible code but does not explicitly require another complete 18-run integrated GPU training execution; the group decides whether to undertake it for final audit.

## Release and packaging order

1. Amandi completes E3. All members record the separate held-out decision only after selected configurations/checkpoints are frozen.
2. Each owner evaluates the original selected models through approved guarded workflows. Verify hashes, per-seed metrics and mean/sample SD; integrate actual test accuracy/loss and train–test gaps into the register and report. Reuse E2's official test result as the E3 baseline comparison, not a newly selected baseline.
3. Assemble four portable executable notebooks, corresponding source/configs, exact split, appropriate requirements and a reproduction README. Use a clean extracted ZIP environment; exercise all default result workflows and synthetic training paths, record dependencies and test outputs; decide full training rerun requirements separately. Historical notebooks and private evidence remain in the repository/archive, not extra submission notebooks.
4. Integrate the report using the reviewed E1 and E2 drafts, Amandi's verified E3 section and the combined E4 draft; write a conclusion only after the actual findings. Check all figures against formal data, in-text citations against bibliography, contribution declarations and final word count (3,000 excluding references and individual contributions; confirm table/caption convention).
5. Confirm deadline, exact naming, reference style and individual marking mechanism through module leader/DLE. Inspect final PDF and ZIP and obtain team approval.

No official test data were accessed or release created during this review. No other member's historical source, metrics or ownership were altered.

## E1 remaining packaging details
Include `notebooks/Exercise_1_MLP_Submission.ipynb` as the single exercise-numbered E1 notebook in the extracted final submission, with the verified 23-file original bundle under its own original run folder (or an agreed reproducible local alternative) and dependency/reproduction instructions. Bundle SHA-256 `3722dbb3e713a54571939ddc36b8e6900a59bb60b5f19fc92fbf66f0f1b9c4a8`; user must transfer it into shared packaging location. Exact historic Colab exports were temporary; saved notebook outputs verified, independent historical export-byte audit NOT CHECKED. During final clean ZIP execution persist and independently rehash new local outputs, not replace historical formal results. Actual released evaluation evidence must be included before final submission; no repeated official evaluation merely for packaging.


### E2 portable candidate — verified development modes
E1 portability integrated in PR #30; E4 integration in PR #27. E2 candidate `notebooks/Exercise_2_CNN_Portable.ipynb` passed independent fresh results/preflight executions and original checkpoint verification; merged into main through PR #32 on 4 December 2026 (merge commit `f4306b3264aa41158b36e59d1609bab2056e83c9`). [Verification archive](https://drive.google.com/file/d/1_XyG-r-pluCdkjaJTI7gR6Ix0jKO5Hz5/view) and [original checkpoint/evidence bundle](https://drive.google.com/file/d/1xNGvhZYkuoSazzXm9wKidJoPrOiqoYCt/view). See `docs/EXERCISE_2_PORTABLE_HANDOVER.md` for hashes, dependencies and precise modes. E3 and group-authorised official test evaluation remain blockers; final four-notebook ZIP, clean execution and PDF audit are not complete.

### 2026-12-06 — E1 closure update
E1 official evaluation PASS; evidence ZIP downloaded and verified, full-precision metrics integrated in report draft and experiment register. Final notebook includes original official replay with isolated replay positive and negative checks passed. Full updated notebook clean execution and four-notebook extracted ZIP audit remain NOT CHECKED. E2 verified results are on main (PR #41); E3 acceptance and final PDF/ZIP remain separate gates. Do not repeat official test inference.
