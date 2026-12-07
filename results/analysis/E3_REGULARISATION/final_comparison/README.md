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

Source: E2 held-out selected_metrics.csv and seed JSON files; original E3_TEST_RESULTS_wv3tzaex.zip; E3 formal training archives in the supplied branch ZIP. E3 checkpoint hashes and training/validation accuracies checked against the archives. Ten supplied E2 manifest entries matched; held_out_started.json not supplied.

Group acceptance of existing E3 results is reported by Amandi. The original evaluation metadata retains group_approval_verified=false. The E2 release references E3 combined selection hash c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0, whereas the earlier branch manifest hashes to c292adaddd01bc9814f4b11fd007a7957203999a1d1f4b1cb8dff083055ddf30. Reconcile the exact approved manifest and record the acceptance decision before final merge. No new evaluation or training performed.

Figures: accuracy_comparison and generalisation_gap use mean ± sample SD error bars; test_accuracy_by_seed uses a restricted y-axis to show seed-level differences (not a bar chart). PNG at 300 DPI and SVG supplied.
