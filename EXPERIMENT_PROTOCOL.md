# Experimental protocol
Status: FROZEN — common settings, E1/E2 baselines and E3/E4 condition definitions. Group agreement reported by Juraiz on 2026-12-04. See docs/E3_E4_CONFIGURATION_FREEZE.md. Held-out evaluation is separately controlled and remains NOT RELEASED.
## Mandatory controls
- Use PyTorch and torchvision.datasets.CIFAR10. Preserve official 50,000 training and 10,000 test images.
- Derive validation exclusively from training partition. Save exact disjoint train/validation indices and reuse them for every experiment.
- Test set must not influence training, tuning, checkpoint selection or architecture selection. Freeze configurations before final test evaluation.
- Fit any data-dependent preprocessing only on training subset. Validation/test use deterministic transforms. Augmentation is training-only.
- Compare conditions using matched seeds, epochs, optimiser, learning rate, batch size, preprocessing and selection rule wherever practical; document deviations.
## Frozen common baseline settings
| Setting | Value |
|---|---|
| Train / validation / test | 45,000 / 5,000 / 10,000 |
| Split seed | 42, separate from model seeds |
| Run seeds | 42, 123, 2026 |
| Loss | CrossEntropyLoss with raw logits and integer targets |
| Optimiser | Adam |
| Initial LR | 0.001 |
| Batch size | 128 |
| Epoch budget | 10 fixed epochs per seed and condition |
| Normalisation | Per-channel statistics computed from training subset only; record values |
| Checkpoint rule | Highest validation accuracy; earliest epoch on ties |
| Baseline regularisation | No dropout or augmentation; weight decay 0.0 |
| Hardware and dependency versions | Tesla T4 where feasible; match pilot package pair where available, record actual environment and deviations |
## Models and comparisons
- E1: three linear layers, 3072–512–256–10, ReLU hidden activations, raw output logits; 1,707,274 parameters. Frozen baseline architecture.
- E2: 3×3 convolutions (32/64 channels), ReLU and 2×2 max pooling after each, then 4096→10 linear classifier; exactly three trainable layers, 60,362 parameters. Frozen baseline architecture.
- E3: unchanged E2 reference; separate dropout-only and augmentation-only conditions. Dropout-only p=0.5 after flattening before classifier; augmentation-only RandomCrop(32, padding=4, constant zero padding) followed by RandomHorizontalFlip(p=0.5), before tensor conversion and normalisation. See configs/exercise3.yaml. Use clean training-set evaluation in eval mode for comparable train/test gaps; also retain epoch training metrics.
- E4: three increasing widths and three different depths, six labelled conditions. Specify channels, kernels, depth, classifier and pooling policy; vary only intended dimension. Train all six E4 labels separately (configs/exercise4_width.yaml and configs/exercise4_depth.yaml); reuse requires a later documented module-leader clarification and group amendment. Report all six conditions explicitly. Do not use test results for selection.
## Measurement
Record epoch train/validation loss and accuracy, selected checkpoint epoch, trainable parameters, final clean train accuracy and held-out test accuracy when required, train-test gap in percentage points, elapsed training time if measured, seed, config, split identifier and artifact locations. Aggregate repeated seeds as mean and standard deviation with run count; do not combine incomparable conditions.
Evaluate with model.eval() and no gradients; weight loss and accuracy by sample count. Use model.train() during optimisation. Verify shapes, labels, gradients, parameter counts and split disjointness. Record failures and limitations.
## Development evidence (not final results)
- Exact shared split: `configs/splits/cifar10_split.json`; SHA-256 ID `6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f`. Use saved indices rather than regenerating them. Verified training-only mean (0.4916557226, 0.4823340591, 0.4466792410), std (0.2470811603, 0.2435086963, 0.2615806649).
- E1 pilot: seed 42, 10 epochs, Adam 0.001, batch 128, no dropout/augmentation/weight decay. Validation accuracy 53.36% at epoch 10, minimum validation loss at epoch 3, clean training accuracy 75.57%. See `results/pilots/E1_MLP/20261203T115826224365Z/`. T4 GPU, torch 2.14.1+cu130, torchvision 0.29.1+cu130. Recommend matching this environment for comparisons where feasible. No official test evaluation.
- E2 pilot: seed 42, 10 epochs, identical split, preprocessing, optimiser, batch size and recorded GPU/package environment to E1. Validation accuracy 71.68% at epoch 10, minimum validation loss at epoch 9, clean training accuracy 84.60%, clean training–validation gap 12.92 pp. See `results/pilots/E2_CNN/20261203T141913366910Z-4e5dce29/`. No official test evaluation.
- Both pilots show increasing training–validation separation; E1 validation loss minimum epoch 3, E2 epoch 9. Ten epochs selected as a controlled budget, not demonstrated optimal. Do not change the budget or selection rule in response to held-out performance.
## Approval and release controls
- Approval basis: Juraiz reported all members agreed final configurations and budget and requested execution to begin. The previously proposed common settings are recorded here; no separate meeting minutes or individual signatures were supplied.
- Approved baseline source snapshot: `e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7` (integrated models and framework); common machine-readable config: `configs/baseline.yaml`.
- E1/E2 development training complete. E3/E4 configurations are frozen; execute after condition-specific preflights. Official test evaluation remains disabled until the separate group release is confirmed. Preserve selected checkpoints.
- 2026-12-04: Group agreement reported by Juraiz on 2026-12-04 in the project conversation ('group agreed'), referring to the immediately preceding recommended E3/E4 protocol. No separate signed minutes supplied. No module-leader confirmation of E4 baseline reuse recorded; retain six separately trained labels. Official test release is not included.
## Freeze checklist
- All members approve split, transforms, seeds, architecture, training settings, evaluation and resource budget.
- Shared functions pass tests and smoke runs; record commit and split hash.
- Baseline CNN architecture and reference run configuration fixed before E3/E4 comparisons.
- Test evaluation only after model/config choices are frozen.

## Frozen remaining conditions
- E3: configs/exercise3.yaml. Existing E2 reference; two independent new conditions, six seed runs.
- E4: configs/exercise4_width.yaml and configs/exercise4_depth.yaml. All six labels separately trained, 18 seed runs. No held-out E4 evaluation.
- Record paired seed differences, sample SD, training duration and E4 MACs under the convention in docs/E3_E4_CONFIGURATION_FREEZE.md. Do not infer statistical significance from three seeds. All previous baseline settings unchanged.

## 2026-12-06 amendment — prospective release
The group approval reported by Juraiz authorises remaining original E1/E2 checkpoint-only test evaluation upon integration of the decision and release record, subject to original checkpoint checks. See `docs/HELD_OUT_GROUP_DECISION_2026-12-06.md` and `configs/heldout_group_release_2026-12-06.json`. This dated amendment supersedes prior NOT RELEASED statements for E1/E2 only after integration; no retroactive authorisation or repeat E3 test evaluation, no E4 test evaluation, no tuning or reselection. E3 final reporting acceptance remains conditional on verification.

- 2026-12-06 E1 official checkpoint-only inference completed under corrected release; evidence verified in `results/test/E1_MLP/20261203T191855404613Z/VERIFICATION.md`. Original frozen settings unchanged. Default portable replay does not perform inference and keeps official metrics separate from development and synthetic results. No repeat official evaluation without separately documented new authorisation.
