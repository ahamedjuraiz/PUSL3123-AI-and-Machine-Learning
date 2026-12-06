# Held-out evaluation preparation — NOT RELEASED

Prepared 4 December 2026. This is a plan, not a release or a record of approval. Existing group configuration freeze did not authorise the test partition.

| Owner | Workflow | State |
|---|---|---|
| Juraiz | `notebooks/Exercise_1_MLP_Submission.ipynb` | Updated guard merged (PR #34); historical PR #25 verify-only evidence retained; release pending |
| Shamha | `notebooks/Exercise_2_CNN_Portable.ipynb` | Updated guard merged (PR #34); historical PR #18 verify-only evidence retained; release pending |
| Amandi | Exercise 3 independent dropout and augmentation selected checkpoints and evaluation | Training/validation and evaluation preparation pending |

## Release prerequisites
- Keep all frozen configurations, split, preprocessing and selection rules unchanged. Recommended conservative sequence: finish E3 development training and verify selected checkpoints before opening any official test data. Do not tune from the test results.
- Obtain actual separate group approval from Juraiz, Shamha and Amandi; record the date, decision reference and exact configuration reference (frozen E3/E4 config decision and any approved changes). No fabricated approvals.
- Record both original selection manifest digests in the actual release; additionally record the selected E3 run/checkpoint evidence and its agreed evaluation procedure. The strengthened baseline helper requires `regularisation_selections` with exactly E3-DROPOUT and E3-AUG, each containing the actual `run_id` and canonical `selection_sha256`; `approved_runs` must match both original baselines plus those E3 run bindings exactly. A combined E3 run is permitted only with the same digest for both conditions and independent verification that its manifest covers both. Structure checks cannot authenticate human approval or E3 artefacts; the group must verify those separately. The pending example below deliberately cannot pass the gate. Do not substitute this example for a real decision.
- No E4 test evaluation. E2 reference should use the same released baseline CNN evaluation in E3, not repeat test runs unnecessarily.

```json
{
  "status": "NOT_RELEASED",
  "approved_by": [],
  "decision_reference": "",
  "condition_config_reference": "",
  "all_condition_choices_frozen": false,
  "regularisation_selections": {},
  "approved_runs": {
    "20261203T191855404613Z": "7f46804645b74de5970e4fb4254e6c705dbbafc09417f0dfd5fac31aa6cb9f82",
    "20261203T192959262391Z": "639f4d398bc859c8609351d238e6338473a03b6d60ff8e38bb3ee3fa149e8af6"
  }
}
```

## Verify-only and evaluation sequence
1. E1 verify-only **completed** at `8d9d0cc6da758e562d370187afbd6d90c9ee2ea9`: 19 pinned sources, 23 integrated tests, 23/23 original hashes, canonical approval and three checkpoint records verified; missing release rejected. No dataset access. No repeat verification-only run required unless evidence or code changes.
2. After actual documented group release only, both baseline owners use a fresh matched T4 runtime and actual release file. All selected checkpoint validation checks must pass before test evaluation. No fitting, tuning or selection.
3. Evaluate each frozen E1–E3 condition once per approved seed on the complete 10,000-image test partition using eval mode and deterministic transforms; record per-seed test loss/accuracy and clean-train minus test accuracy (percentage points), mean and sample SD, exact source and environment. Preserve partial failures; investigate rather than overwrite/rerun.
4. Independently verify exported hashes and metrics; then integrate actual results into the shared register, E1/E2 comparison, E3 regularisation tables and report. Keep test fields blank before evaluation.
5. Group final report/ZIP review; no readiness claim before all requirements pass.

Original E1 integrity anchor: prior audit run 20261204T040418529850Z-e90f7488, `original_integrity.json` SHA-256 `2281c463b2f4a9a229ec6ed2be10a76331d758c3e3e792e38422b5ab19c018d0`, retrieved from private Drive and raw file hash verified. Original training run and recovered approval untouched. E2 workflow untouched. No release file created.

## Corrected workflow — merged

Use the updated portable E1/E2 notebooks, not the archival evaluation-only notebooks or historical final modes. Their embedded guard is pinned to `fd235c3f61646b79b86f41941f059293da9ca400`. PR #34 merged and post-merge static review passed. Confirm authentic group decision and all original E3 manifests before supplying a real release. No release exists and no test data have been accessed. Existing output directories block evaluation; never delete partial evidence to repeat a test run.

## 2026-12-06 decision update
See `docs/HELD_OUT_GROUP_DECISION_2026-12-06.md` and `configs/heldout_group_release_2026-12-06.json` for reported unanimous group approval and prospective E1/E2-only release after integration. The combined E3 selection index binding and remaining E3 evidence limitations are explained there. Earlier NOT RELEASED status above is historical. No retrospective authorisation, E3 repeat evaluation or E4 test access.

- 2026-12-06 correction: E3 canonical selection identity excludes the descriptive top-level note, matching the portable E3 notebook. Use corrected release JSON after review/merge; its raw file SHA-256 must be recomputed for E3 trust/acceptance fields. Do not repeat official test inference. No E3 acceptance or runtime execution is claimed by the correction.
