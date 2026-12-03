# Experimental protocol
Status: DRAFT — not approved or frozen. Review by all three members before final experimental runs.
## Mandatory controls
- Use PyTorch and torchvision.datasets.CIFAR10. Preserve official 50,000 training and 10,000 test images.
- Derive validation exclusively from training partition. Save exact disjoint train/validation indices and reuse them for every experiment.
- Test set must not influence training, tuning, checkpoint selection or architecture selection. Freeze configurations before final test evaluation.
- Fit any data-dependent preprocessing only on training subset. Validation/test use deterministic transforms. Augmentation is training-only.
- Compare conditions using matched seeds, epochs, optimiser, learning rate, batch size, preprocessing and selection rule wherever practical; document deviations.
## Proposed starting settings (not approved)
| Setting | Proposal |
|---|---|
| Train / validation / test | 45,000 / 5,000 / 10,000 |
| Split seed | 42, separate from model seeds |
| Run seeds | 42, 123, 2026 if compute permits |
| Loss | CrossEntropyLoss with raw logits and integer targets |
| Optimiser | Adam |
| Initial LR | 0.001 |
| Batch size | 128 |
| Epoch budget | Both matched 10-epoch pilots completed; choose common final budget after group review of both validation curves and compute. Not frozen. |
| Normalisation | Per-channel statistics computed from training subset only; record values |
| Checkpoint rule | Highest validation accuracy; earliest epoch on ties |
| Baseline regularisation | No dropout or augmentation; no weight decay unless agreed |
| Hardware and dependency versions | TBD; record actual environment |
## Models and comparisons
- E1: three linear layers, 3072–512–256–10, ReLU hidden activations, raw output logits; 1,707,274 parameters. Pilot implementation tested; final configuration pending agreement.
- E2: proposed 3×3 convolutions (32/64 channels), ReLU and 2×2 max pooling after each, then 4096→10 linear classifier; exactly three trainable layers, 60,362 parameters. Pilot tested; final configuration pending agreement.
- E3: unchanged E2 reference; separate dropout-only and augmentation-only conditions. Dropout location/rate and transformations TBD. Use clean training-set evaluation in eval mode for comparable train/test gaps; also retain epoch training metrics.
- E4: three increasing widths and three different depths, six labelled conditions. Specify channels, kernels, depth, classifier and pooling policy; vary only intended dimension. Baseline reuse only if identical configuration and run evidence; report all six conditions explicitly. Do not use test results for selection.
## Measurement
Record epoch train/validation loss and accuracy, selected checkpoint epoch, trainable parameters, final clean train accuracy and held-out test accuracy when required, train-test gap in percentage points, elapsed training time if measured, seed, config, split identifier and artifact locations. Aggregate repeated seeds as mean and standard deviation with run count; do not combine incomparable conditions.
Evaluate with model.eval() and no gradients; weight loss and accuracy by sample count. Use model.train() during optimisation. Verify shapes, labels, gradients, parameter counts and split disjointness. Record failures and limitations.
## Development evidence (not final results)
- Exact provisional shared split: `configs/splits/cifar10_split.json`; SHA-256 ID `6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f`. Use saved indices rather than regenerating them. Verified training-only mean (0.4916557226, 0.4823340591, 0.4466792410), std (0.2470811603, 0.2435086963, 0.2615806649).
- E1 pilot: seed 42, 10 epochs, Adam 0.001, batch 128, no dropout/augmentation/weight decay. Validation accuracy 53.36% at epoch 10, minimum validation loss at epoch 3, clean training accuracy 75.57%. See `results/pilots/E1_MLP/20261203T115826224365Z/`. T4 GPU, torch 2.14.1+cu130, torchvision 0.29.1+cu130. Recommend matching this environment for comparisons where feasible. No official test evaluation.
- E2 pilot: seed 42, 10 epochs, identical split, preprocessing, optimiser, batch size and recorded GPU/package environment to E1. Validation accuracy 71.68% at epoch 10, minimum validation loss at epoch 9, clean training accuracy 84.60%, clean training–validation gap 12.92 pp. See `results/pilots/E2_CNN/20261203T141913366910Z-4e5dce29/`. No official test evaluation.
- Both pilots show increasing training–validation separation; E1 validation loss minimum epoch 3, E2 epoch 9. A common 10-epoch budget is a reasonable proposal for discussion, not an approved decision. Consider longer validation-only pilot if the group requires evidence of later improvements; no tuning on official test data. Retain accuracy-based checkpoint selection once approved.
## Freeze checklist
- All members approve split, transforms, seeds, architecture, training settings, evaluation and resource budget.
- Shared functions pass tests and smoke runs; record commit and split hash.
- Baseline CNN architecture and reference run configuration fixed before E3/E4 comparisons.
- Test evaluation only after model/config choices are frozen.
