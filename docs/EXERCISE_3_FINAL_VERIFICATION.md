# Exercise 3 — current verification and handover

## Current E3 closure status — 2026-12-06

**ML-007C: In progress; PR #36 remains draft.** Six formal training runs are complete (three seeds per independent condition, ten epochs each). Archive integrity: 6/6 archive hashes, 78/78 payload hashes, 60 epoch records and six selected checkpoint hashes rechecked against the supplied branch snapshot. Formal release commit `15100b17e610491a8c33b8bc1ede9293ef45a7fc` authorises training only. Original training evidence: `results/training/E3_REGULARISATION/formal_campaign/0`–`5`.

- Independent restoration: Amandi reported six restored models and matching clean-training/validation accuracies to two decimal places. Full-precision accuracy/loss audit ZIP and environment evidence not supplied for review; gate remains NOT CHECKED for full metric reproduction.
- Combined manifest, 60 epoch rows, six selected rows and aggregate results prepared in `results/training/E3_REGULARISATION/aggregated_training/` (local deliverable; remote integration unverified).
- Portable coursework notebook `notebooks/Exercise_3_Regularisation.ipynb`: saved results reproduction and synthetic preflight outputs inspected, no recorded cell errors. Fresh CPU kernel execution reported; fresh Colab provisioning and approved training/evaluation paths not checked. Default uses validation-only results. Synthetic preflight is not formal experiment evidence.
- Original executed test notebook `validation/Exercise_3_test_evaluation.ipynb` recovered; original export `results/test/E3_REGULARISATION/E3_TEST_RESULTS_wv3tzaex.zip` preserved. Export SHA-256 `34ab66ead82541b996ba6c04778feaf3c29b504a69d2efa8e3ed648ba4249683` matches saved notebook. The evaluation occurred after E3 selection but without verified repository-wide release (`group_approval_verified: false`). Group approval was reported by Amandi in chat; this does not satisfy the formal release guard. Acceptance remains pending; do not rerun, retrain, delete or modify original evidence. E1/E2 official test results pending; group-wide release NOT_RELEASED. The deviation is not by itself proof of test-driven tuning.
- No post-test experimental changes have been reported; retain explicit member confirmation as a separate review requirement. Do not infer personal contributions from generated files.
- Next: Amandi supplies Task 3 audit ZIP, confirms post-test decisions, integrates updated notebook/analysis/records; group reviews deviation and decides whether to accept existing test results and authorise remaining baseline evaluations. Final report, extracted submission audit and merge approval remain pending.

## Acceptance gates

| Gate | Status |
|---|---|
| Formal archive integrity | PASS |
| Full-precision independent metric reproduction | NOT CHECKED — export missing |
| Saved portable results and synthetic preflight outputs | PASS — inspected, not rerun in this update |
| Formal held-out release verification at original E3 evaluation | FAIL |
| Acceptance of existing test results | NOT CHECKED — group decision |
| Fresh Colab environment and final submission | NOT CHECKED |

## Chronology
On 6 December 2026 formal training and selection preceded the separate Colab test evaluation. The original notebook records validation reproduction before test inference; the export was supplied at 18:22 Sri Lanka time (12:52 UTC). Exact cell execution timestamps and complete evaluation-time dependency inventory are not independently established. Subsequent correction work preserved original evidence, used validation-only comparisons and prepared the portable notebook. No repeated official evaluation is authorised.
