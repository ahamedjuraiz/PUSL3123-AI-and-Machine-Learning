# Group held-out evaluation decision — 2026-12-06

Approval basis: Juraiz reported “group approved” on 6 December 2026 in the shared project conversation, referring to the proposed decision to record E3's deviation and authorise remaining E1/E2 checkpoint-only test evaluations. All three members (Juraiz, Shamha, Amandi) approved as reported by Juraiz; individual signed minutes were not independently supplied.

## Decision and scope

Prospectively authorise evaluation of the three original E1 and three original E2 validation-selected checkpoints (seeds 42, 123, 2026) once the release record is integrated and each owner's original checkpoint checks pass. No fitting, tuning, reselection, extra test runs or E4 test evaluation. Reuse the identical E2 test results in E3. Preserve all original E3 evidence; do not repeat its test evaluation or backdate authorisation.

The E3 verification document on PR #36 records six formal training selections before test inference on 6 December, but the original evaluation had group_approval_verified: false. Original export SHA-256 34ab66ead82541b996ba6c04778feaf3c29b504a69d2efa8e3ed648ba4249683 is reported matched to the executed notebook. No post-test experimental changes have been reported. The deviation is not evidence by itself of leakage. Acceptance of existing E3 results for final reporting is conditional on Amandi's explicit confirmation of no test-driven decisions and full-precision restoration/evidence review; those checks remain open. The remaining frozen E1/E2 evaluations are separately authorised, not contingent on changing E3 results.

## Selection bindings

Original E1/E2 run IDs and canonical selection digests are pinned by the merged release guard. E1 original manifest retrieved; E2 digest uses the existing verified record and pinned guard (original standalone manifest not retrieved in this review). E3 source: PR #36, feature-amandi-e3-regularisation, results/training/E3_REGULARISATION/aggregated_training/combined_selection_manifest.json, Git blob ec827bb6ce16b6e01dc31d1c15ebd6130bb539d5. Raw SHA-256 c292adaddd01bc9814f4b11fd007a7957203999a1d1f4b1cb8dff083055ddf30 matches the aggregate inventory. Canonical sorted compact JSON SHA-256 5782da754e8d9fc667c56b2c0fde47c918e72dba0d40bb0730d75e5bd8ca25ce. Six index entries matched the corresponding original receipts for condition, seed, checkpoint digest, selection file digest, archive digest, permit digest and training-only status. Prior branch verification documents 6/6 archive and 78/78 payload checks; those binary checks and full restoration were not rerun in this review.

Compatibility decision: E3 used six individually acknowledged runs rather than one combined training run. The existing guard supports a shared selection digest for both conditions. Assign the immutable combined index the release inventory identifier E3-combined-selection-ec827bb6ce16b6e01dc31d1c15ebd6130bb539d5 (the guard field is named run_id). This is a combined selection record identifier, not an invented training run or replacement of the six original run IDs. Both E3 conditions bind exactly the same index, which covers all six originals; no model, original manifest, or guard code is changed. Review this interpretation before merging the release.

Release file: configs/heldout_group_release_2026-12-06.json. Structural checks alone cannot authenticate human approval or underlying artifacts. The release applies only to remaining E1/E2 evaluations; inclusion of E3 selections is an integrity binding, not permission to rerun E3. Use updated portable notebooks and preserve separate output folders.

## Remaining actions

Juraiz and Shamha: review and integrate this decision, use the release with original checkpoints, verify exported metrics/hashes and hand the E2 per-seed and aggregate test accuracy and clean train–test gaps to Amandi. Amandi: supply missing restoration evidence and explicit no-post-test-change confirmation; retain deviation record and use the same E2 baseline results in E3. All: final report and submission audit remain pending.
