# Exercise 4 — Effects of CNN width and depth

Six CNN conditions were trained separately using the common CIFAR-10 partition, training-fitted normalisation, Adam optimiser and ten-epoch budget across seeds 42, 123 and 2026. Checkpoints were selected by maximum validation accuracy, with earliest-epoch tie-breaking. Width varied channel counts while retaining two convolutional layers; depth added 64-channel convolutions before the second pooling layer, retaining the classifier dimensions. W32 and D2 were independently trained despite their equivalent architectures and identical development metrics. Table E4-1 summarises the observed accuracy and complexity.

## Width

Increasing width improved mean selected validation accuracy from 68.66% to 71.68% and 72.80%. The gain diminished: W64 improved on W32 by only 1.12 ± 0.58 percentage points (pp) in paired seed comparisons, while requiring 2.61 times the parameters and 3.67 times the multiply–accumulate operations (MACs). Mean training duration increased from 139.60 to 156.24 seconds on the Tesla T4.

Mean epoch-ten training loss decreased from 0.7640 to 0.5300 and 0.3932 (Figure E4-1). However, mean validation loss reached its minimum at epochs ten, eight and six, respectively; W64's validation loss subsequently increased from 0.825 to 0.911 despite declining training loss. Clean train–validation gaps increased from 6.46 to 11.70 and 12.98 pp. These patterns are consistent with greater overfitting as width increased, although W64 still achieved the highest selected validation accuracy among width conditions. W32 offers a defensible accuracy–complexity compromise within this budget. Widening also increases classifier input size, so the improvement cannot be attributed solely to convolutional features.

## Depth

Increasing depth improved mean selected validation accuracy from 71.68% to 73.60% and 74.83%. Paired gains over D2 were 1.92 ± 0.62 pp and 3.15 ± 0.94 pp. Mean epoch-ten training loss declined from 0.5300 to 0.4111 and 0.4049 (Figure E4-1). D4 initially lagged but subsequently surpassed shallower models in validation accuracy (Figure E4-2). Mean validation loss increased after minima at epochs eight, seven and eight, respectively, while training loss continued declining. Clean train–validation gaps widened to 11.70, 12.26 and 14.25 pp, indicating increased training fit alongside improved validation performance.

D4 required 4.34 times D2's MACs, although measured mean training duration increased by only 11.9% (138.56 to 155.04 seconds). MACs exclude bias, activation and pooling operations and do not directly measure runtime. D3 represents a possible efficiency compromise; D4 maximised observed validation accuracy. Although substantially deeper networks can encounter optimisation difficulties (He et al., 2016), no comparable degradation was observed among these shallow variants within the fixed budget.

## Comparative interpretation and limitations

D4 attained 2.03 pp higher mean selected validation accuracy than W64 with fewer parameters but greater theoretical computation. Consequently, parameter count alone is insufficient to rank computational cost. Both axes altered capacity, and widening additionally changed classifier size. The experiment was not factorial or compute-matched, so it cannot establish whether depth is universally preferable to width. The measured durations are specific to the recorded hardware and training setup. The increasing clean train–validation gaps and post-minimum validation losses suggest a need to balance capacity against generalisation. Results across three seeds on one partition describe limited stochastic variation, not statistical significance or performance on independent datasets. No official test evaluation was performed for Exercise 4.

Table E4-1. Six independently trained conditions (three seeds each). Validation accuracy is selected-checkpoint mean ± sample SD; training loss is the epoch-ten mean.

| Condition | Conv. layers | Channels | Parameters | MACs/image (M) | Val. accuracy (%) | Train loss |
|---|---:|---|---:|---:|---:|---:|
| W16 | 2 | 16,32 | 25,578 | 1.64 | 68.66 ± 0.35 | 0.7640 |
| W32 | 2 | 32,64 | 60,362 | 5.64 | 71.68 ± 0.72 | 0.5300 |
| W64 | 2 | 64,128 | 157,578 | 20.73 | 72.80 ± 0.14 | 0.3932 |
| D2 | 2 | 32,64 | 60,362 | 5.64 | 71.68 ± 0.72 | 0.5300 |
| D3 | 3 | 32,64,64 | 97,290 | 15.08 | 73.60 ± 0.49 | 0.4111 |
| D4 | 4 | 32,64,64,64 | 134,218 | 24.52 | 74.83 ± 0.31 | 0.4049 |

## Figure and integration notes (outside report prose)

- Figure E4-1: Training cross-entropy across ten epochs for width (left) and depth (right). Lines show seed means; shaded areas indicate ± one sample SD (n=3). Shared vertical scale. Use original-formal-results `matched_training_loss.png` or SVG.
- Figure E4-2: Validation accuracy across ten epochs for width (left) and depth (right). Lines show seed means; shading indicates ± one sample SD (n=3). Shared vertical scale. Use `matched_validation_accuracy.png` or SVG; epoch-wise curves differ from selected maxima.
- Optional Figure E4-3: Mean selected validation accuracy for all six conditions; error bars show ± one sample SD (n=3). Use `selected_validation.png` or SVG. Omit if duplicating Table E4-1.
- Formal results mode exports from run `reproduce_results_20261204T124034819806Z-d4de7b2c`; [audited export folder](https://drive.google.com/drive/folders/1TjqEO7Jrzr9MmD3T6uWkJw9JwC5fDrno). Saved figures also embedded in `validation/Exercise_4_Results_Verified.ipynb`. Regenerate locally with default mode in `notebooks/Exercise_4_Width_and_Depth.ipynb`; do not use synthetic figures or rerun formal training merely to reproduce plots.
- Sources: original width/depth aggregate, epoch and paired summaries under `results/training/E4_WIDTH/20261204T053754745235Z/` and `results/training/E4_DEPTH/20261204T062554392727Z-e69f8cb3/`; original owner drafts retained. He, K., Zhang, X., Ren, S. and Sun, J. (2016), 'Deep residual learning for image recognition', CVPR, DOI 10.1109/CVPR.2016.90 (existing E4-S01 ledger; no numerical extrapolation).
- Combined provisional 600-word allocation; count tables and captions conservatively within the overall limit until clarified. Final figure numbering and placement pending. Brief rechecked: PDF page 4 (printed p.5), E4 requirements 1–7. This is a proposed integrated section for Shamha and Amandi's review, not their approval or a final report. No new training or literature claim beyond existing verified evidence.
