# Exercise 1 — Multi-layer perceptron classifier

## Architecture and experimental method

CIFAR-10 comprises 60,000 colour images of 32 × 32 pixels spanning ten classes (Krizhevsky, Nair and Hinton, n.d.). Using PyTorch and torchvision, the official 50,000-image training partition was divided into 45,000 training and 5,000 validation images (split seed 42). Identical ordered indices were retained across experiments. The official 10,000-image test partition was reserved for final evaluation. Channel-wise normalisation statistics were fitted exclusively to the training subset and applied unchanged to all partitions, preventing validation or test statistics from influencing preprocessing.

The multi-layer perceptron (MLP) flattened each image into a 3,072-element vector and comprised three trainable linear layers (3,072 → 512 → 256 → 10). ReLU followed both hidden layers, introducing non-linearity; otherwise, successive linear layers would collapse into one affine transformation. The output layer returned ten raw logits. The architecture contained 1,707,274 trainable parameters, including biases. Cross-entropy was appropriate for mutually exclusive class prediction using integer class labels and raw logits (PyTorch, n.d.). Adam uses estimates of first and second gradient moments to adapt parameter updates (Kingma and Ba, 2015). The optimiser was retained across conditions to control variation, rather than assumed optimal.

Each of three seeds (42, 123 and 2026) used a learning rate of 0.001, batch size 128 and ten epochs without dropout, augmentation or weight decay. The earliest epoch achieving maximum validation accuracy determined checkpoint selection. Following the separate group release, the three original selected checkpoints were evaluated on all 10,000 official test images per seed, without further training or reselection.

## Results and interpretation

Table E1-1. Selected-checkpoint performance across three seeds (mean ± sample SD; accuracy in %, gaps in percentage points (pp)).

| Metric | MLP |
|---|---:|
| Training loss during selected epoch | 0.867 ± 0.116 |
| Clean training loss | 0.759 ± 0.106 |
| Validation loss | 1.507 ± 0.069 |
| Test loss | 1.518 ± 0.074 |
| Clean training accuracy (%) | 73.46 ± 3.84 |
| Validation accuracy (%) | 52.83 ± 0.48 |
| Test accuracy (%) | 52.47 ± 0.31 |
| Clean train–validation gap (pp) | 20.64 ± 3.52 |
| Clean train–test gap (pp) | 21.00 ± 4.10 |

Selected epochs were 10, 7 and 10 respectively. Figure E1-1 shows mean epoch training and validation cross-entropy. Training loss fell from 1.654 at epoch one to 0.801 at epoch ten, whereas validation loss reached a minimum of 1.411 at epoch three before increasing to 1.562. Mean epoch training accuracy rose from 41.39% to 71.49%, but validation accuracy increased from 46.73% to 52.53%. Epoch-wise training metrics accumulate during optimisation; clean training metrics instead evaluate fixed selected weights. Selection epochs also differ among seeds.

Official test accuracies of 52.49%, 52.76% and 52.15% produced a mean only 0.36 pp below validation accuracy. The paired train–test gap of 21.00 pp and rising validation loss support the interpretation that substantial overfitting persisted under the fixed training budget. The small validation–test difference is consistent with similar performance on the two unseen partitions, rather than evidence that overfitting was absent. Increasing confidence in incorrect predictions could explain rising validation cross-entropy despite relatively stable accuracy, although calibration was not measured.

Flattening preserves pixel values in a fixed order but imposes neither explicit spatial locality nor shared weights. The first dense layer alone contains 1,573,376 parameters. This motivates the CNN comparison in Exercise 2, although the MLP results alone cannot isolate the causes of its generalisation gap. Small test-accuracy variation across three seeds indicates consistency on this fixed dataset, not uncertainty across independent datasets. The ten-epoch budget supports controlled comparison but does not establish optimal duration. Independent restoration reproduced all three original validation and clean training metrics exactly; this supports checkpoint reproducibility, not independent retraining.

## Figure and reference notes (outside report prose)
- Figure E1-1 caption: Training and validation cross-entropy over ten epochs for the MLP (mean ± sample SD across three seeds). Checkpoints selected by highest validation accuracy, earliest epoch on ties. Original train_loss.png/SVG, run 20261203T191855404613Z. Cross-reference the matched E1/E2 loss plot instead of duplicating curves if space is limited.
- Optional Figure E1-2: original train_accuracy.png, epoch-wise training and validation accuracy; not selected-checkpoint clean training accuracy.
- Krizhevsky, A., Nair, V. and Hinton, G. (n.d.) CIFAR-10 and CIFAR-100 datasets. https://www.cs.toronto.edu/~kriz/cifar.html (official page inspected; it requests citation of Krizhevsky's 2009 technical report, Learning Multiple Layers of Features from Tiny Images. Bibliographic listing verified; linked full text not accessible during this check. Verify Chapter 3 before extending the claims).
- PyTorch (n.d.) CrossEntropyLoss. https://docs.pytorch.org/docs/stable/generated/torch.nn.modules.loss.CrossEntropyLoss.html (current documentation confirms raw logits and class-index semantics; not the exact runtime version).
- Kingma, D.P. and Ba, J. (2015) 'Adam: A Method for Stochastic Optimization', ICLR. https://arxiv.org/abs/1412.6980 (conference metadata confirmed; existing ledger records prior full-paper inspection).
- Empirical evidence: original aggregate_metrics.csv and epoch_metrics.csv; results/comparison/E1_E2/selected_comparison.csv; results/validation/E1_MLP_checkpoint/20261204T040418529850Z-e90f7488/VERIFICATION.md.
- Verification-only closure: PR #25, saved execution `8d9d0cc6da758e562d370187afbd6d90c9ee2ea9`; 19 pinned source files, 23 tests, 23 original hashes, all three selections and absent-release rejection passed. No dataset was loaded. This is internal provenance, not test performance.
- Target 700 words; count final text/captions/tables conservatively within the report-wide 3,000-word limit, unless the module leader specifies a different counting convention. Retain source access limitations in the ledger. Brief rechecked: PDF page 3 (printed p.4), E1 requirements 1–5. See docs/ASSESSMENT_CONTRACT_AND_REPORT_AUDIT.md.

- Internal provenance (exclude from report prose): PR #30 portable development results reproduced 3 selected/30 epoch rows and 7 aggregate metrics plus the clean train–validation gap; fresh CPU preflight passed 23 tests. Independent original raw 23-file bundle, strict CPU checkpoint loads and all seven aggregate values verified. Original official test evaluation completed on 6 December; see the separate verified held-out evidence. No additional training or repeated test evaluation.
- Official test evidence: `results/test/E1_MLP/20261203T191855404613Z/selected_metrics.csv`, `aggregate_metrics.csv` and `VERIFICATION.md`. Report uses paired gaps and sample SD across seeds. Do not repeat official evaluation.
