# CNN reproducibility and pre-Exercise 4 corrective QA

Owner: Shamha (ML-009 / ML-006B). Status: independent CNN restoration audit passed; clean submission reproduction pending. No frozen training source, configuration, checkpoint or result changed.

## Current findings
- E2 run 20261203T192959262391Z: PR #12 merged; 20/20 tests, 3 seeds × 10 epochs, 25 original artifact hashes verified; validation accuracy 71.68 ± 0.72 percentage points. Training evidence intact; independent checkpoint restoration passed (see verified audit below).
- Latest PR #13 corrected preflight at 6fd42cd8a4a890c884786573f87084fa28b10625: 23 tests passed in 6.10 seconds, MLP approval and selection verified, unreleased evaluation rejected, no CIFAR-10 accessed. PR #13 subsequently merged. Its verify-only stage does not reload actual weights or evaluate validation. Coordinate with Juraiz.
- PR #10 subsequently merged; preserve corrected E1 approval sidecar. PR #14 merged as a proposal, not an approval. Neither E4 formal runs nor held-out evaluation are authorised by this QA.

## Independent CNN checkpoint audit
Open validation/ML-009_CNN_Checkpoint_Verification.ipynb on fix-shamha-cnn-reproducibility in a fresh Colab Tesla T4 runtime. Run all and authorise Drive. It reads original training evidence and the existing CIFAR-10 archive, extracts only the five training batches and class metadata to temporary local storage, verifies pinned source, manifest and 25 artifacts, exact split, original approval and selection, metadata, shapes and finite weights. It restores each model independently, evaluating only the original 5,000 validation examples without optimisation. New outputs: MyDrive/PUSL3123-ML-Coursework/validation/E2_CNN_checkpoint/<audit_id>/. Original artifacts remain read-only.

Acceptance: all five audit stages PASS; source-restoration cell succeeds; three checkpoints; selected epochs 10/10/7; validation accuracies 71.68%, 72.40%, 70.96%; loss within absolute or relative 1e-5 tolerance; 5,000 samples per seed; originals unchanged; training_performed=false and test_partition_evaluated=false. Missing cache or mismatches are blockers to investigate, not reasons to retrain. Keep failure evidence. Save executed notebook and verify the new manifest before marking complete.

## Dependency reconciliation
Observed E2 formal-training environment is captured in validation/environments/E2_CNN_20261203T192959262391Z.json, derived from the executed notebook. Its numerical packages match the E1 approved run per PR #13 environment record. Historical requirements.txt and requirements-exercise2.txt pin other torch/torchvision/numpy/pytest/matplotlib versions. Preserve historical files until a clean install is validated; do not uninstall compatible Colab GPU wheels. The audit checks observed torch, torchvision and numpy versions, records other deviations and never auto-installs replacements. Observed versions are an environment record, not an install-tested lock or guarantee of package availability. PyYAML 6.0.4 vs pilot 6.0.3 is a minor recorded deviation; no numerical effect assumed.

For submission, agree a supported local/Colab environment, verify available compatible wheel pair from the official index, document installation, run the full current suite and all four final exercise notebooks from a fresh extracted ZIP. Pin validated dependencies including matplotlib; verify output paths without private GitHub/Drive reliance; record differences. PR #13 covers general environment instructions; this record complements it.

## Coordinated remaining work
| Gate | Owner | Evidence / next action |
|---|---|---|
| Independent E2 checkpoint restoration | Shamha | Audit executed, outputs and 8 hashes verified; see audit evidence. |
| E1 recovery and shared safeguards | Juraiz | Corrected PR #13 preflight passes 23 tests; PR #10/#13 merged. Extend tests for actual restoration and failure paths where required. |
| E3 access/dropout/augmentation | Amandi | Confirm access and independent condition definitions before training; preserve E2 baseline. |
| E4 depth/width | Shamha / Juraiz | Agree exact 3+3 conditions and reuse policy; PR #14 proposal merged, PR #16 width preparation open. No formal E4 runs before approvals and QA resolution. |
| Evidence access | All | Owners grant authorised team access and record confirmation; no public links or permission changes in this task. |
| Report/brief | All | Confirm reference style, deadline and original requirements; expand verified literature ledger. |
| Clean final ZIP | Shamha coordinates | Test fresh extracted bundle with four executable exercise notebooks and dependencies; preserve development evidence separately. |
| Held-out release | All | Record release binding exact selection digests after E3/E4 choices frozen; evaluation only, no retraining. |

No new formal result rows. Independent checkpoint restoration verified; clean install not yet verified.

## Verified audit outcome
Audit 20261203T200701737343Z-9424f99b, [executed notebook](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/blob/67b9e85041917482e3615e7476961831773348d5/validation/ML-009_CNN_Checkpoint_Verification.ipynb). All five stages passed; 8/8 new artifact hashes match the Drive manifest; 25 original files rehashed unchanged. Validation accuracy and loss exactly match original values for each seed. See `results/validation/E2_CNN_checkpoint/20261203T200701737343Z-9424f99b/VERIFICATION.md` and [private Drive folder](https://drive.google.com/drive/folders/12r9pKpKqhiHbTQjpftb_b3akLRI399h4). No training or test evaluation. No package differences. Clean install remains a separate acceptance gate.
