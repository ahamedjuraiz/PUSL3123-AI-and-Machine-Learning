# Exercise 4 — Effect of CNN width

Three CNN width conditions retained two convolutional layers, ReLU activations, max-pooling and a ten-class linear classifier, while increasing channel counts from 16/32 (W16) to 32/64 (W32) and 64/128 (W64). Each condition used the frozen CIFAR-10 split, preprocessing, Adam settings and ten-epoch budget across seeds 42, 123 and 2026. Checkpoints were selected by maximum validation accuracy, using the earliest epoch for ties.

Mean selected validation accuracy increased from 68.66% to 71.68% and 72.80%, with sample standard deviations of 0.35, 0.72 and 0.14 percentage points (pp), respectively (Table E4-W; n = 3). The marginal improvement diminished. Relative to the medium model, the wide model gained 1.12 ± 0.58 percentage points in paired seed comparisons while requiring 2.61 times the parameters (157,578 versus 60,362) and 3.67 times the theoretical MACs (20.73 versus 5.64 million per image). Mean training duration increased from 139.60 to 156.24 seconds on the Tesla T4. MACs exclude activation, pooling and bias operations and are not measured runtime.

At epoch ten, mean training loss decreased across widths (0.764, 0.530 and 0.393; Figure E4-W1). Nevertheless, the mean validation loss minimum occurred at epochs ten, eight and six, respectively. For the wide model, validation loss subsequently increased from 0.825 to 0.911 despite declining training loss. Selected-checkpoint clean training–validation accuracy gaps also widened from 6.46 to 11.70 and 12.98 percentage points, consistent with increasing overfitting. Thus, greater capacity improved training fit but produced comparatively modest validation gains beyond medium width.

The medium model offers a defensible accuracy–complexity compromise under this fixed budget, whereas the widest achieved the highest selected validation accuracy. Widening also enlarges the classifier input, preventing attribution solely to convolutional feature capacity. Three seeds on one split capture limited variability, and the results establish neither statistical significance nor held-out generalisation.

## Table and figure material (integration-ready; provisional labels)

Table E4-W. Width comparison using three independent runs per condition. Validation accuracy is selected-checkpoint mean ± sample SD; training loss is the mean at epoch ten.

| Condition | Channels | Parameters | MACs/image (million) | Validation accuracy (%) | Epoch-10 training loss |
|---|---|---:|---:|---:|---:|
| E4-W16 | 16, 32 | 25,578 | 1.64 | 68.66 ± 0.35 | 0.7640 |
| E4-W32 | 32, 64 | 60,362 | 5.64 | 71.68 ± 0.72 | 0.5300 |
| E4-W64 | 64, 128 | 157,578 | 20.73 | 72.80 ± 0.14 | 0.3932 |

- Figure E4-W1: Mean training cross-entropy by epoch for the three widths; shading shows ± one sample SD across three seeds (original train_training_loss.png/SVG).
- Figure E4-W2: Mean validation accuracy (%) by epoch for the three widths; shading shows ± one sample SD across three seeds (original train_validation_accuracy_pct.png/SVG). Epoch-wise curves are not the mean of independently selected maxima.
- Optional Figure E4-W3: Selected-checkpoint mean validation accuracy versus first-convolution channel count (second convolution has twice as many channels); error bars show ± one sample SD across three seeds (original train_width_comparison.png/SVG).
- Combine width and depth into one six-row table and matched panels if space permits; retain distinct W32 and D2 records. Final numbering and word-count convention are pending.
- Empirical source: `results/training/E4_WIDTH/20261204T053754745235Z/` (aggregate, paired summary and epoch metrics). Original 300 dpi figures inspected; nine matched-T4 restorations exactly reproduce selected validation accuracy/loss and clean-training accuracy. `results/validation/E4_WIDTH_checkpoint/20261204T081055992082Z-30c272b6/restoration.csv`. No E4 test claims.
