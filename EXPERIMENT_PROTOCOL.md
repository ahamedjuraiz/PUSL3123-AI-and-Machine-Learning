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
| Epoch budget | TBD following training-only/validation pilot and compute review |
| Normalisation | Per-channel statistics computed from training subset only; record values |
| Checkpoint rule | Highest validation accuracy; earliest epoch on ties |
| Baseline regularisation | No dropout or augmentation; no weight decay unless agreed |
| Hardware and dependency versions | TBD; record actual environment |
## Models and comparisons
- E1: exactly three trainable layers (three linear layers); hidden dimensions TBD.
- E2: exactly three trainable layers (proposed two convolutions and one linear classifier); pooling/activations permitted; architecture TBD.
- E3: unchanged E2 reference; separate dropout-only and augmentation-only conditions. Dropout location/rate and transformations TBD. Use clean training-set evaluation in eval mode for comparable train/test gaps; also retain epoch training metrics.
- E4: three increasing widths and three different depths, six labelled conditions. Specify channels, kernels, depth, classifier and pooling policy; vary only intended dimension. Baseline reuse only if identical configuration and run evidence; report all six conditions explicitly. Do not use test results for selection.
## Measurement
Record epoch train/validation loss and accuracy, selected checkpoint epoch, trainable parameters, final clean train accuracy and held-out test accuracy when required, train-test gap in percentage points, elapsed training time if measured, seed, config, split identifier and artifact locations. Aggregate repeated seeds as mean and standard deviation with run count; do not combine incomparable conditions.
Evaluate with model.eval() and no gradients; weight loss and accuracy by sample count. Use model.train() during optimisation. Verify shapes, labels, gradients, parameter counts and split disjointness. Record failures and limitations.
## Freeze checklist
- All members approve split, transforms, seeds, architecture, training settings, evaluation and resource budget.
- Shared functions pass tests and smoke runs; record commit and split hash.
- Baseline CNN architecture and reference run configuration fixed before E3/E4 comparisons.
- Test evaluation only after model/config choices are frozen.
