# E4 depth formal run — independent verification

Owner: Shamha. Run `20261204T062554392727Z-e69f8cb3`. Executed notebook `f85fa8d50759973aa99f59f911659cd3731a0629`, blob `3e83282458afbef50b98c51b4321285ce6723d32` (PR #22). [Private original Drive evidence](https://drive.google.com/drive/folders/1OXhrx3vUp0XjSjryvO1e_G8rIj_zPR57). Original evidence retained unchanged.

## Verification gates

| Criterion | Gate | Evidence |
|---|---|---|
| Executed code | PASS | All six cells executed without error; only blank-line whitespace differs from prepared notebook; 36 tests passed in 4.06 s; three GPU smoke checks passed. |
| Source and frozen controls | PASS | 22 source-manifest Git blob IDs match pinned snapshot and implementation tree `cccc5b33a8b6e0cade894bbd0c8b917e0798fea6`; copied baseline, split, depth YAML and freeze document Git blobs match. Canonical approval digest `f99cd1a99777916938d33d600ec5cf73fce8db81afd96e8bd59868f226752bba` independently recomputed. |
| Development partition | PASS | 45,000/5,000 indices disjoint and cover 50,000; ordered split digest matches frozen ID; train-only statistics and six extracted file names match. |
| Artefact integrity | PASS | 50/50 provider SHA-256 checksums match manifest, and all 50 downloaded raw files independently rehashed and matched, including all 9 checkpoints and 18 seed JSON records. Manifest itself SHA-256 `5798eb2750be371c40bdde1bf67a9cbf6501a56fbe923391deaf1c6f378a1aec`. |
| Metric consistency | PASS | 677 numerical comparisons (absolute tolerance 1e-10) across nine per-seed metrics, all 90 epoch records, selected checkpoint rules, aggregate means/sample SD, six paired rows and ten paired-summary rows. All 30 D2 epoch CSV rows exactly match the original E2 epoch CSV after removing condition field. |
| Checkpoint loading | PASS | All nine downloaded checkpoints loaded using torch 2.10.0+cpu, weights_only=True, strict state loading into the exact depth model Git blob ee12a084e54ab95fee13255f1a10a3ad71725b45. Checked metadata, selected epoch and validation record, parameter/MAC counts, finite tensors and finite 2×10 synthetic logits. No actual development data re-evaluated in this independent audit. |
| Runtime | PASS | Recorded Tesla T4, CUDA 13.0, Python 3.13.16; torch 2.14.1+cu130, torchvision 0.29.1+cu130, NumPy 2.4.6, PyYAML 6.0.4, pytest 8.4.2, matplotlib 3.10.0. No package differences from baseline. |
| Figure quality | PASS (original PNG visual review) | Training loss and validation accuracy 2100×1260; selected validation comparison 1800×1200; approximately 300 dpi. Legible axes/legends, complete epochs, matching scales, mean and sample SD. All six PNG/SVG hashes verified. Report captions must identify n=3 and selected-epoch vs epoch-10 metrics; final PDF placement pending. |
| Official test | NOT APPLICABLE | E4 validation-only, no test metrics, no test batch extraction; official test remains unreleased. |
| Combined submission notebook / ZIP | NOT CHECKED | Coordinate with width owner; final clean execution pending. |

## Verified aggregate results

| Metric | D2 | D3 | D4 |
|---|---:|---:|---:|
| Selected validation accuracy (%), mean ± SD (pp) | 71.68 ± 0.72 | 73.60 ± 0.49 | 74.83 ± 0.31 |
| Selected training loss | 0.5670 | 0.5053 | 0.4239 |
| Selected validation loss | 0.8586 | 0.7982 | 0.7746 |
| Epoch-10 mean training loss | 0.5300 | 0.4111 | 0.4049 |
| Epoch-10 mean validation accuracy (%) | 71.34 | 73.29 | 74.13 |
| Clean training accuracy (%) | 83.38 | 85.86 | 89.09 |
| Clean train–validation gap (pp) | 11.70 | 12.26 | 14.25 |
| Parameters | 60,362 | 97,290 | 134,218 |
| MACs per image | 5,644,288 | 15,081,472 | 24,518,656 |
| Training duration (s), mean ± SD | 138.56 ± 1.29 | 145.95 ± 0.98 | 155.04 ± 1.16 |

Paired D3–D2 validation gain 1.92 ± 0.62 pp; D4–D2 3.15 ± 0.94 pp. D4 gains 1.23 pp over D3, at additional 36,928 parameters and 9,437,184 MACs. All three conditions exhibit late divergence between falling training loss and rising validation loss: minima at epochs 8/7/8 (D2/D3/D4). D4's mean validation accuracy is highest, but its 14.25 pp gap is larger than D2's 11.70 pp. No test-generalisation or significance claim. D2 independently trained, never counted as reused E2 observation.

Exact CSV and original manifest copies retained in this directory; checkpoints, plots and detailed JSON originals remain in the private Drive folder. Independent CPU loading is not a second full T4 validation evaluation or independent retraining. Report-writing skill archive and original brief not directly retrievable in this check; recorded brief/rubric, existing verified literature ledger and actual evidence used. No new reference assertions beyond ledger. Reference style, word-count convention and group review remain pending.
