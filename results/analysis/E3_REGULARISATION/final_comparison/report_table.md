# Exercise 3 — final numerical comparison

Means ± sample SD across seeds 42, 123 and 2026. Accuracy is in %, gaps in percentage points (pp).

| Metric | Baseline CNN | Dropout | Augmentation |
|---|---:|---:|---:|
| Clean training accuracy (%) | 83.38 ± 2.93 | 79.17 ± 0.33 | 74.01 ± 0.67 |
| Validation accuracy (%) | 71.68 ± 0.72 | 73.14 ± 0.75 | 71.93 ± 0.23 |
| Test accuracy (%) | 71.33 ± 0.48 | 72.98 ± 0.19 | 72.38 ± 0.51 |
| Training–test gap (pp) | 12.05 ± 2.45 | 6.19 ± 0.19 | 1.63 ± 0.59 |
| Test loss | 0.8821 ± 0.0096 | 0.7893 ± 0.0070 | 0.8015 ± 0.0156 |
| Trainable parameters | 60,362 | 60,362 | 60,362 |
