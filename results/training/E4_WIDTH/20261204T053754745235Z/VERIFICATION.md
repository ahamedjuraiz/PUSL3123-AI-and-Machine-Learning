# Width training verification — 4 December 2026

Owner: Juraiz. Run: 20261204T053754745235Z. [Private Drive original artefacts](https://drive.google.com/drive/folders/1OOcd-1YDp9Ucq5WwjaP9QCdHQPTrN9q4). Executed notebook commit 913e0ce55926c8af07bd825dcfd81feb210b3263; preflight commit 999d036dbb6aacc86833d0377c38f03eaaec0e14. Only executable change: MODE=train. Frozen decision at 97bf984ff16ae4abea3cc0b3e9565caf38b1af85; embedded source 9eaf8d520e712df6e77b824f3e68d25f7a669812. Exact split ID 6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f.

- PASS: 18 source files, frozen decision, 23/23 tests (5.69 s), architecture and parameter checks, 45,000/5,000 split and normalization assertions in saved notebook.
- PASS: nine independent runs, three seeds per width, ten epochs each. 90 epoch records retrieved; earliest maximum validation accuracy independently checked against all nine selected epochs.
- PASS: 46 manifest-listed artefacts matched (44 Drive provider SHA-256 checksums, two direct file hashes for environment and run summary). Includes nine checkpoints, nine histories, nine seed metrics and 19 root files. This checks file integrity, not independent checkpoint deserialisation.
- PASS: summary confirms no official test evaluation; held-out CSV fields blank.
- PASS: means and sample standard deviations recomputed from nine selected metrics rows. W32 validation and clean training accuracy reproduce E2 per-seed results exactly.
- Environment: Tesla T4, Python 3.13.16, torch 2.14.1+cu130, torchvision 0.29.1+cu130, numpy 2.4.6, PyYAML 6.0.4, pytest 8.4.2, matplotlib 3.10.0, CUDA 13.0. Record Python/package versions and do not assume identical runtime across members.
- PASS: independent fresh T4 checkpoint restoration; all nine validation accuracies/losses and clean-training accuracies reproduced exactly, all 46 original hashes rechecked and unchanged; 14/14 restoration-output hashes independently matched. See `results/validation/E4_WIDTH_checkpoint/20261204T081055992082Z-30c272b6/VERIFICATION.md`.
- PASS: all three original PNGs visually inspected; readable axes and legends, 300 dpi. Explain sample SD error bars in the final width comparison caption.
- NOT CHECKED: full final submission notebook execution, final PDF placement and final group approval.
- CSVs in this directory are readable text copies retrieved from Drive. Original binary checkpoints, original figures and full histories remain in the private run folder; no access changes made.

## Analysis checks
Mean selected validation accuracy W16/W32/W64: 68.66/71.68/72.80% (sample SD 0.35/0.72/0.14 pp). Clean train–validation gaps 6.46/11.70/12.98 pp. Epoch-10 training loss 0.7640/0.5300/0.3932. Mean validation loss minima at epochs 10/8/6; for W64 mean loss rises from 0.8246 at epoch 6 to 0.9114 at epoch 10. Paired W64 minus W32 selected accuracy +1.12 ± 0.58 pp, all three positive. MAC formula: 32²×3×9×c1 + 16²×c1×9×c2 + 8²×c2×10 (exclude bias, pooling, ReLU). Counts 1,642,496 / 5,644,288 / 20,725,760. W64/W32 parameters 2.61×, MACs 3.67×. Distinguish validation accuracy from test accuracy and selected-checkpoint measures from fixed-budget endpoint measures.

## Handover
Review width report draft and coordinate integration after reconciling latest main, integrate width and depth into one E4 submission notebook with Shamha. No retraining indicated. Held-out release remains separate.
