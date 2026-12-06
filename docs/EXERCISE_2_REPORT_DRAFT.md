# Exercise 2 — Convolutional neural network

**Working report draft; not submission-final.** Training, validation and CNN held-out findings are verified. The matched MLP test comparison awaits E1's verified export. References use provisional author–date formatting; confirm the required style.

## Architecture and method

The baseline CNN comprised two convolutional layers and one fully connected classifier. The 32 × 32 RGB input passed through 32 and 64 filters respectively, using 3 × 3 kernels, unit stride and one-pixel padding. Each convolution was followed by ReLU and 2 × 2 max pooling, producing a 64 × 8 × 8 feature tensor. Flattening yielded 4,096 inputs to the ten-class linear classifier. Local receptive fields and shared weights exploit spatial structure, enabling learned features to be reused across image locations, unlike the MLP's fully connected input representation (LeCun et al., 1998; Krizhevsky et al., 2012). Pooling reduces spatial resolution while preserving prominent responses.

Both architectures used identical 45,000/5,000 training/validation partitions, training-fitted channel normalisation, Adam (learning rate 0.001), cross-entropy on raw logits, batch size 128 and ten epochs across seeds 42, 123 and 2026. No dropout, augmentation or weight decay was applied. The earliest epoch achieving maximum validation accuracy determined each selected checkpoint. Clean training accuracy was measured after restoration in evaluation mode.

## Comparative results

| Metric (mean ± sample SD, n=3) | MLP | CNN |
|---|---:|---:|
| Trainable parameters | 1,707,274 | 60,362 |
| Clean training accuracy (%) | 73.46 ± 3.84 | 83.38 ± 2.93 |
| Selected validation accuracy (%) | 52.83 ± 0.48 | 71.68 ± 0.72 |
| Selected training loss | 0.867 ± 0.116 | 0.567 ± 0.074 |
| Selected validation loss | 1.507 ± 0.069 | 0.859 ± 0.009 |
| Clean train–validation gap (pp) | 20.64 ± 3.52 | 11.70 ± 2.27 |
| Official test accuracy (%) | Pending | 71.33 ± 0.48 |
| Clean train–test gap (pp) | Pending | 12.05 ± 2.45 |

The CNN achieved an 18.85 percentage-point validation advantage despite using 96.46% fewer parameters. Its smaller clean train–validation gap suggests improved generalisation within the development partition. Figure E2-1 compares mean epoch losses: MLP validation loss increased to 1.562 at epoch ten despite declining training loss, whereas CNN validation loss reached 0.847 at epoch eight before rising to 0.871. CNN training loss continued falling to 0.530. Thus, both architectures exhibited some divergence between training and validation behaviour, particularly the MLP. Higher classification confidence on incorrect examples could contribute to increasing cross-entropy despite relatively stable accuracy, although calibration was not measured.

## Critical discussion

Convolutional locality and parameter sharing provide a plausible explanation for the CNN's advantage, but the comparison changes architecture and capacity simultaneously; it cannot isolate the independent causal effect of either. Despite fewer parameters, the CNN required a mean 138.15 seconds of training versus 130.89 seconds for the MLP on the recorded T4 environment. Parameter count alone therefore does not establish computational efficiency. Three seeds capture limited stochastic variability on one fixed split, rather than uncertainty across independent datasets. The fixed ten-epoch budget supports comparability but does not establish either architecture's optimal training duration. Independent checkpoint restoration reproduced all three CNN validation accuracies and losses exactly, supporting recorded-run reproducibility.

Following the documented group release, the original CNN checkpoints achieved 71.33 ± 0.48% test accuracy and test loss of 0.8821 ± 0.0096 across three seeds. Accuracy was 0.35 pp below validation accuracy, while the clean train–test gap remained 12.05 ± 2.45 pp. These results support transfer to the official unseen partition but indicate residual overfitting. **[Integrate the verified MLP test comparison here once available.]**

## Figure and reference notes (outside report prose)

- Figure E2-1: matched_loss.svg, mean per-epoch training and validation cross-entropy ± sample SD, n=3. Figure E2-2 (optional): matched_accuracy.svg; epoch training accuracy is measured during optimisation, not the selected checkpoint's clean training accuracy. Use consistent report numbering.
- Table E2-1: selected_comparison.csv; losses at each seed's validation-selected epoch, not necessarily epoch ten. CNN test cells use the verified held-out export; MLP test cells remain pending.
- LeCun, Y., Bottou, L., Bengio, Y. and Haffner, P. (1998) 'Gradient-based learning applied to document recognition', Proceedings of the IEEE, 86(11), pp. 2278–2324. https://leon.bottou.org/papers/lecun-98h (author bibliography and abstract verified in existing ledger).
- Krizhevsky, A., Sutskever, I. and Hinton, G.E. (2012) 'ImageNet classification with deep convolutional neural networks', Advances in Neural Information Processing Systems, 25. https://proceedings.neurips.cc/paper_files/paper/2012/hash/c399862d3b9d6b76c8436e924a68c45b-Abstract.html (original sections 1 and 4.1 verified in existing ledger).
- Cite shared dataset, loss and optimiser references from E1 as appropriate; do not duplicate bibliography entries. These sources support architectural principles, not a numerical prediction for CIFAR-10. Reference style and actual word count require final report integration.
