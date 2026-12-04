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
| E1/E2/E3 portable examiner-facing notebooks | NOT CHECKED | Juraiz E1, Shamha E2, Amandi E3; preserve executed original notebooks, provide local data/output paths, no private Drive requirement |
| Four-notebook final ZIP | NOT CHECKED | Shamha coordinates clean extracted-directory execution, dependency capture, packaging and README |
| Final report PDF | NOT CHECKED | Amandi integrates actual results; all verify captions, references, word count and layout |
| Contribution statements and final group approval | NOT CHECKED | Each member confirms genuine contributions; all approve final submission |

## Concrete portability finding

The historical `notebooks/Exercise_1_MLP_Final.ipynb` and `notebooks/Exercise_2_CNN_Final.ipynb` currently default to `MODE = "train"` and contain Colab Drive mounting. They are verified historical training evidence, not yet final examiner-facing notebooks. Do not overwrite their saved outputs. Prepare separate portable submission copies (or explicit local mode with no private credentials) after the held-out metrics are available; use the existing separate evaluation-only workflows for the original selected checkpoints. Do not enable the historical E1 `final` mode to retrain and evaluate a new model in place of the original checkpoints. The final notebooks must include actual training/evaluation logic and reproducible results, not just CSV replay. For optional fresh reproduction use distinct output folders; preserve original results and clearly label deviations. No full integrated E4 GPU reproduction is claimed. The supplied brief requires executable and reproducible code but does not explicitly require another complete 18-run integrated GPU training execution; the group decides whether to undertake it for final audit.

## Release and packaging order

1. Amandi completes E3. All members record the separate held-out decision only after selected configurations/checkpoints are frozen.
2. Each owner evaluates the original selected models through approved guarded workflows. Verify hashes, per-seed metrics and mean/sample SD; integrate actual test accuracy/loss and train–test gaps into the register and report. Reuse E2's official test result as the E3 baseline comparison, not a newly selected baseline.
3. Assemble four portable executable notebooks, corresponding source/configs, exact split, appropriate requirements and a reproduction README. Use a clean extracted ZIP environment; exercise all default result workflows and synthetic training paths, record dependencies and test outputs; decide full training rerun requirements separately. Historical notebooks and private evidence remain in the repository/archive, not extra submission notebooks.
4. Integrate the report using the reviewed E1 and E2 drafts, Amandi's verified E3 section and the combined E4 draft; write a conclusion only after the actual findings. Check all figures against formal data, in-text citations against bibliography, contribution declarations and final word count (3,000 excluding references and individual contributions; confirm table/caption convention).
5. Confirm deadline, exact naming, reference style and individual marking mechanism through module leader/DLE. Inspect final PDF and ZIP and obtain team approval.

No official test data were accessed or release created during this review. No other member's historical source, metrics or ownership were altered.
