# Independent E1 checkpoint restoration — verification

Original approved training run 20261203T191855404613Z. Frozen source e0aba309c0e2a5e5810b4a2482bda7c1f295e1e7.

- Saved notebook commit 64ce1b7750b68b1f1271005bb80d8d1a0f5e42c7; all seven executable cells match prepared commit 6d61937814933fa0e869e6ff12e124b3ed54bf01.
- Five stages PASS; 17 pinned source files and 23 original artefacts verified. Recorded Python, all six package versions, T4 and CUDA match approved E1.
- All three checkpoints exactly reproduce validation accuracy/loss on 5,000 samples and clean training accuracy/loss on 45,000 samples per seed; zero recorded differences. Original evidence unchanged. No fitting or official test evaluation.
- Nine manifest entries matched Drive provider SHA-256 metadata; audit status and restoration CSV directly inspected. Original evidence: https://drive.google.com/drive/folders/1in0rO4kjarxhAoxxNAzH2kI9gkwPa6R3.
- CPU preflight saved commit be17748603c58ac48a8b95037f6ce76886724990, separate evidence. Not equivalent to full matched restoration.
- Final held-out release and four-notebook submission audit pending.
