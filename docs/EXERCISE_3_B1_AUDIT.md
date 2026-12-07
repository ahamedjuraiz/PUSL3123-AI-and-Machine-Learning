# Exercise 3 — B1 runner audit

Status: local synthetic checks passed; Colab verification and group review pending. Based on the verified staged tree of commit `8d06771` plus the prepared documentation update subsequently committed as `1f3281d`. No live repository inspection. No formal training or official test evaluation.

## Changes and acceptance gates
| Finding | Action / remaining gate |
|---|---|
| A 40-character SHA was accepted as provenance without checking source identity | Formal training now hard-locked in both notebook and runner. B3 must bind an actual committed archive and verified source inventory before unlocking. |
| Failure could leave completed runs without aggregate records | Persist per-run epoch rows and atomic progress journal; record active condition and completed count on exception or KeyboardInterrupt. Completed runs are retained; interrupted in-flight epochs and abrupt runtime loss are not guaranteed recoverable. |
| Regression failure before output creation did not export evidence | Final notebook cell can export the regression log alone after such a failure. Colab download path still needs verification. |
| Unknown trainable condition could fall back to baseline | Reject unknown and reference-only IDs before creating run directory. |
| Source hash inventory excluded notebook and experiment register | Include both in new run configuration and source-change check. Historical manifests remain historical; do not rewrite them to match new code. |
| Training archive allowlist exists | New synthetic tar tests check exact six allowed members, excluded test member, wrong digest and duplicate member rejection. The production archive digest and real torchvision loading remain unverified in B4. |
| Official evaluation not implemented | Keep evaluation locked. Genuine release binding and verify-only negative tests required before evaluation. |
| Result reproduction uses baseline and formal CSVs | Formal schema/paired comparisons, baseline provenance, pandas dependency and result reproduction remain to be verified before submission. |

## Local execution
CPU, Python 3.13.5, torch 2.10.0+cpu, torchvision 0.25.0+cpu. Full suite: 55 passed (2.84 s); notebook local-directory execution: 55 passed (2.34 s), two synthetic conditions, four epoch rows, selected epoch 1 for both, manifest verified and archive created. Seven added regression cases. Synthetic fixture archive only, no CIFAR-10 downloaded or opened. Colab-specific execution not independently checked. Local directory notebook execution used an explicit temporary output parent. Notebook explanatory markdown subsequently clarified the hard lock; executable cells unchanged.

## Next
Amandi: independently execute updated notebook in Colab CPU and retain outputs, successful ZIP and any failed attempts. Review and commit changes on feature branch only. B2: independently restore original and revised synthetic checkpoints. B3: deterministic repeat and real commit provenance; B4: matched GPU and actual training-only preprocessing; B5: group readiness decision. Keep formal metrics registers and frozen configs unchanged. Historical evidence bytes must remain untouched.

## Colab and committed evidence follow-up
B1 completed in Colab CPU: 55 tests passed in 5.48 s, two synthetic fits, four epoch rows, selected epoch 1 for both. Commit `1074caf73235dbec0fcbff2a0f125dcbfdf900d2`; B1 evidence 15/15 and source 33/33 exact checksums verified; earlier evidence manifests preserved (33/33 evidence checksums across all three prior bundles). B2 subsequently reproduced the four historical checkpoints' saved evaluation metrics exactly in Colab. See `EXERCISE_3_B2_VERIFICATION.md`. Formal provenance, persistent storage and real data gates remain pending.
