# Exercise 2 — verified official held-out results (6 December 2026)

Owner: Shamha. Original CNN run `20261203T192959262391Z`. The group release was integrated in PR #39 and corrected in PR #40. The original validation-selected checkpoints (seeds 42, 123, 2026; selected epochs 10, 10, 7) were evaluated once each; no fitting or reselection. The corrected release and original source are preserved.

| Seed | Clean train accuracy (%) | Validation accuracy (%) | Official test accuracy (%) | Clean train–test gap (pp) | Test loss |
|---|---:|---:|---:|---:|---:|
| 42 | 84.60 | 71.68 | 71.48 | 13.12 | 0.89286349 |
| 123 | 85.50 | 72.40 | 71.72 | 13.78 | 0.87886692 |
| 2026 | 80.04222222 | 70.96 | 70.80 | 9.24222222 | 0.87447362 |
| Mean ± sample SD | 83.38 ± 2.93 | 71.68 ± 0.72 | 71.33 ± 0.48 | 12.05 ± 2.45 | 0.8821 ± 0.0096 |

Amandi: use these exact original baseline results in E3, with matched seeds and sample SD; use the full-precision CSV rather than rounded table values. No repeated test evaluation. E3 existing-test acceptance remains a separate decision.

## Evidence and audit
- Executed GitHub notebook `validation/Exercise_2_Official_Evaluation_Executed.ipynb`, blob `8a578d69f9e97c8e1b93498e8d7510fdc20bc2fe`; counters 1–15, no cell errors, 23/23 tests in 3.90 s, held-out complete. Compared to merged portable source: setup cell and five configuration substitutions, otherwise only trailing whitespace differences.
- Original 25/25 manifest bytes and original selection canonical SHA-256 `639f4d398bc859c8609351d238e6338473a03b6d60ff8e38bb3ee3fa149e8af6` rechecked. The exported release SHA-256 is `4bf717d4e57638f4a1e17ecc27538aee0766e1fcd7028ba7d013a33b31054851`. The actual evaluation environment records Tesla T4, CUDA 13.0, torch 2.14.1+cu130, torchvision 0.29.1+cu130, NumPy 2.4.6, PyYAML 6.0.4, Python 3.13.16.
- All 21 full-run SHA-256 digests independently match both Drive provider metadata and downloaded raw bytes; all 11 inner held-out artefact hashes independently match. 84 numerical comparisons (seed JSON versus selected CSV, original training fields, each gap and nine aggregate means/SDs) passed. Completion record states 10,000 test samples per seed.
- Full evidence archive (including original development comparison output, outer manifest and Drive-executed notebook): [Google Drive](https://drive.google.com/file/d/1pEbuBOZ7sKNCCc2o7v4VuMKhKngAMPFP/view), 975,009 bytes, SHA-256 `7caf7bc75b5ae9dacc57a04823e99efe05f71a01d313d61719bc9bfd044336c5`. Drive notebook blob `2eb2d1fdd226bd5c24a89c81325bcfe1606861c2` is the saved Drive export, not claimed byte-identical to GitHub. The archive was rehashed and uploaded checksum verified.
- Raw held-out outputs, run status, environment and provenance preserved under `results/test/E2_CNN/20261203T192959262391Z/`. The copied full-export manifest refers to the complete external archive, not the smaller Git evidence directory. The raw generated register contains temporary Colab paths; the shared register adds exactly three original E2 rows with stable references, preserving all existing rows. Original E2 development CSVs, frozen protocol and other results remain unchanged.

## Pending
Merge the official-results PR; integrate E1 official metrics into the matched report and default portable evidence workflows, and E3 after its separate acceptance. Final packaging and clean installation/execution audit, contribution confirmation and final PDF/group approval remain open. No further official test inference is needed.
