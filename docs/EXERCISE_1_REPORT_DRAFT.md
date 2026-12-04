# Exercise 1 — Multi-layer perceptron classifier

**Working report draft — development results only.** Complete the held-out paragraph after the separate evaluation release. References are provisionally author–date.

## Architecture and experimental method

CIFAR-10 consists of 60,000 colour images of 32 × 32 pixels spanning ten classes (Krizhevsky, Nair and Hinton, n.d.). Using PyTorch and torchvision, the official 50,000-image training partition was divided into 45,000 training and 5,000 validation images with split seed 42. Identical ordered indices were retained for all experiments. The official 10,000-image test partition was reserved for final evaluation. Channel-wise normalisation statistics were fitted exclusively to the training subset, preventing validation or test statistics from influencing preprocessing.

The multi-layer perceptron (MLP) flattened each image into a 3,072-element vector and comprised three trainable linear layers: 3,072 → 512 → 256 → 10. ReLU followed both hidden layers to introduce non-linearity; the final layer returned ten raw logits. The architecture contained 1,707,274 trainable parameters, including biases. Cross-entropy was appropriate for mutually exclusive class prediction, using integer class labels without applying softmax before the loss (PyTorch, n.d.). Adam adapts updates using estimates of the first and second gradient moments (Kingma and Ba, 2015). The learning rate was fixed at 0.001, with batch size 128 and ten epochs for each of three seeds (42, 123 and 2026). No dropout, augmentation or weight decay was applied. Each selected checkpoint corresponded to the earliest epoch attaining maximum validation accuracy; the official test partition was not used for selection.

## Results and interpretation

| Metric (mean ± sample SD, n=3) | MLP |
|---|---:|
| Selected training loss | 0.867 ± 0.116 |
| Selected validation loss | 1.507 ± 0.069 |
| Clean training accuracy (%) | 73.46 ± 3.84 |
| Selected validation accuracy (%) | 52.83 ± 0.48 |
| Clean train–validation gap (pp) | 20.64 ± 3.52 |
| Official test accuracy (%) | Pending |

Selected epochs were 10, 7 and 10 respectively, yielding validation accuracies of 53.36%, 52.42% and 52.70%. Figure E1-1 presents mean epoch training and validation cross-entropy. Training loss fell from 1.654 at epoch one to 0.801 at epoch ten. In contrast, mean validation loss reached its minimum of 1.411 at epoch three and increased to 1.562 by epoch ten. Mean epoch training accuracy increased from 41.39% to 71.49%, while mean validation accuracy increased from 46.73% to 52.53%. These epoch-wise values differ from selected-checkpoint results because the selection epoch varied between seeds and clean training accuracy was calculated after restoration.

The divergence between declining training loss and rising validation loss is consistent with overfitting under the fixed training budget. Increasing confidence in incorrect validation predictions could raise cross-entropy while classification accuracy remains similar, although calibration was not measured. Flattening retains pixel values in a fixed order but does not explicitly impose spatial locality or shared weights. The first dense layer alone contains 1,573,376 trainable parameters, making this a substantial-capacity baseline despite its shallow structure. This motivates the convolutional comparison in Exercise 2; the MLP results alone cannot establish which architectural properties caused the generalisation gap.

The relatively small variation in selected validation accuracy across three seeds suggests consistent development performance on the fixed split, not an estimate of variation across independent datasets. The ten-epoch budget supports controlled comparisons but does not establish optimal training duration. Independent checkpoint restoration reproduced the validation and clean-training metrics for all three seeds exactly, supporting reproducibility of the saved checkpoints without demonstrating independent retraining or held-out generalisation.

**[HELD-OUT RESULTS — PENDING]** Insert the verified mean and sample SD of test accuracy and clean train–test gap, then interpret the findings against the development observations. Do not substitute validation accuracy for test accuracy.

## Figure and reference notes (outside report prose)
- Figure E1-1: original train_loss.png/SVG, mean training and validation cross-entropy per epoch ± sample SD, n=3; original run 20261203T191855404613Z. Cross-reference the matched E1/E2 loss plot instead of duplicating curves if space is limited.
- Optional Figure E1-2: original train_accuracy.png, epoch-wise training and validation accuracy; not selected-checkpoint clean training accuracy.
- Krizhevsky, A., Nair, V. and Hinton, G. (n.d.) CIFAR-10 and CIFAR-100 datasets. https://www.cs.toronto.edu/~kriz/cifar.html (official page inspected; it requests citation of Krizhevsky's 2009 technical report, Learning Multiple Layers of Features from Tiny Images. Bibliographic listing verified; linked full text not accessible during this check. Verify Chapter 3 before extending the claims).
- PyTorch (n.d.) CrossEntropyLoss. https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CrossEntropyLoss.html (current documentation confirms raw logits and class-index semantics; not the exact runtime version).
- Kingma, D.P. and Ba, J. (2015) 'Adam: A Method for Stochastic Optimization', ICLR. https://arxiv.org/abs/1412.6980 (conference metadata confirmed; existing ledger records prior full-paper inspection).
- Empirical evidence: original aggregate_metrics.csv and epoch_metrics.csv; results/comparison/E1_E2/selected_comparison.csv; results/validation/E1_MLP_checkpoint/20261204T040418529850Z-e90f7488/VERIFICATION.md.
- Target 700 words; complete the test paragraph and count final text/captions/tables according to the confirmed convention.
