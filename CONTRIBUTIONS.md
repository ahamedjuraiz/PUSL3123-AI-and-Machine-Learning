# Individual contributions
Record verified work, not planned ownership, commit volume or unperformed activities. Each member reviews their entries before submission.

Approved responsibilities are listed in PROJECT_STATUS.md. Log only observed actions; each member confirms their individual intellectual and practical contributions before submission.

| Date | Member | Category | Actual contribution | Evidence (PR, commit, run, section) | Reviewer / verification |
|---|---|---|---|---|---|
| 2026-12-03 | Juraiz | validation | Executed Colab framework validation and loss-guard regression notebooks, saved outputs to GitHub | PR #3 validation notebook; PR #5 regression notebook | Saved outputs verified |
| 2026-12-03 | Juraiz | experiments | Executed seed-42 ten-epoch MLP development pilot, saved notebook and experimental artifacts | PR #7; run 20261203T115826224365Z | Saved notebook and Drive epoch CSV verified |
| 2026-12-03 | Shamha | validation / experiments | Executed integrated 20-test suite, GPU smoke and matched seed-42 ten-epoch CNN pilot in Colab; saved executed notebook to GitHub and exported artifacts to Drive | PR #8; commit `f0b21308d85337f098f2a87c50100d45ae6b9795`; run 20261203T141913366910Z-4e5dce29 | Notebook outputs, Drive history/summary and artifact checksums verified; member confirmation required |
| 2026-12-04 | Shamha | validation | Executed final CNN synthetic preflight, integrated test suite and two synthetic seed runs; saved outputs to GitHub | PR #11; commit `9fbaf0a7ff98cfea428dfbf67f2a8eaed241d0a7` | Saved notebook outputs verified; member confirmation required |
| 2026-12-04 | Juraiz | Experiments and validation | Executed approved three-seed MLP training in Colab T4; saved notebook and training artefacts | PR #10, run 20261203T191855404613Z | Verified notebook outputs, Drive metrics, three checkpoint checksums; test evaluation pending |
| 2026-12-04 | Shamha | experiments and validation | Executed frozen three-seed CNN training (30 epochs), saved executed notebook and checkpoint/metric evidence | PR #12; commit `751cf316727a7410cb837ff206ed281bcc4d177f`; run 20261203T192959262391Z | Verified notebook, Drive CSVs and 25 hashes; held-out release pending; member confirmation required |
| 2026-12-04 | Shamha | validation / reproducibility | Executed independent fresh-runtime CNN checkpoint restoration audit, reproduced all three validation accuracies and losses, saved audit notebook and evidence | PR #15; commit `67b9e85041917482e3615e7476961831773348d5`; audit 20261203T200701737343Z-9424f99b | Seven code cells, five stages and eight Drive artifact hashes verified; member confirmation required |
| 2026-12-04 | Juraiz | validation | Executed final MLP synthetic preflight and saved outputs | PR #9; commit `426b3c1a7cf609e3e6cc1f329a96aae2f12cd278` | 20/20 tests and two synthetic runs verified; no official data |
| 2026-12-04 | Juraiz | validation / reproducibility | Executed corrected quality audit preflight and saved outputs | PR #13; commit `6fd42cd8a4a890c884786573f87084fa28b10625` | 23/23 tests, three MLP checkpoint hashes and release rejection verified; no model restoration claimed |
| 2026-12-04 | Juraiz | validation | Executed all three width architecture checks and six synthetic seed runs, saved plots and notebook | PR #16; commit `2d3e3cf74616e8e5a3df92d799641c5c4dd09405` | 23/23 tests and saved notebook outputs verified; no real-data width results |
| 2026-12-04 | Juraiz | validation / reproducibility | Executed corrected isolated CPU installation notebook and saved outputs | PR #17; `5327511b37eb29e668fe8c0a5630c55d2c277698` | Checked subprocess calls completed; exact pytest count and freeze output not captured |

| 2026-12-04 | Juraiz | validation / reproducibility | Executed revised CPU preflight and matched T4 restoration; saved notebooks and separate audit artefacts | PR #17; `be17748603c58ac48a8b95037f6ce76886724990`, `64ce1b7750b68b1f1271005bb80d8d1a0f5e42c7` | All three original checkpoint metrics reproduced exactly on T4; nine GPU audit hashes verified; member confirmation required |

Categories: implementation, experiments, validation, analysis, writing, integration, review. Track effort where useful; review workload at milestones and rebalance fairly.
