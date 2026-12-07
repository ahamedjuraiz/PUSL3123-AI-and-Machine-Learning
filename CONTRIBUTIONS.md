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
| 2026-12-04 | Shamha | validation | Executed CNN evaluation-only verification notebook; saved outputs, confirmed 23 tests passed and missing release rejected without accessing the dataset | PR #18; commit `a5f5fc390f0b3220c15822e89f0c8cf0ce1896b8` | All four executable cells unchanged and passed; member confirmation required |

| 2026-12-04 | Juraiz | validation | Executed final MLP synthetic preflight and saved outputs | PR #9; commit `426b3c1a7cf609e3e6cc1f329a96aae2f12cd278` | 20/20 tests and two synthetic runs verified; no official data |
| 2026-12-04 | Juraiz | validation / reproducibility | Executed corrected quality audit preflight and saved outputs | PR #13; commit `6fd42cd8a4a890c884786573f87084fa28b10625` | 23/23 tests, three MLP checkpoint hashes and release rejection verified; no model restoration claimed |
| 2026-12-04 | Juraiz | validation | Executed all three width architecture checks and six synthetic seed runs, saved plots and notebook | PR #16; commit `2d3e3cf74616e8e5a3df92d799641c5c4dd09405` | 23/23 tests and saved notebook outputs verified; no real-data width results |
| 2026-12-04 | Juraiz | validation / reproducibility | Executed corrected isolated CPU installation notebook and saved outputs | PR #17; `5327511b37eb29e668fe8c0a5630c55d2c277698` | Checked subprocess calls completed; exact pytest count and freeze output not captured |
| 2026-12-04 | Juraiz | validation / reproducibility | Executed revised CPU preflight and matched T4 restoration; saved notebooks and separate audit artefacts | PR #17; `be17748603c58ac48a8b95037f6ce76886724990`, `64ce1b7750b68b1f1271005bb80d8d1a0f5e42c7` | All three original checkpoint metrics reproduced exactly on T4; nine GPU audit hashes verified; member confirmation required |
| 2026-12-04 | Shamha | validation | Executed approved depth synthetic preflight; saved integrated test output, six synthetic runs and three figures | PR #21; commit `4cb9dbecb73e9f0bcf1127062a84e0e69fdfd841` | Five unchanged cells, 36 tests and completion output verified; member confirmation required |
| 2026-12-04 | Shamha | experiments and validation | Executed all nine approved depth training runs in matched T4 Colab, saved the notebook and experimental artefacts to Drive | PR #22; commit `f85fa8d50759973aa99f59f911659cd3731a0629`; run `20261204T062554392727Z-e69f8cb3` | Six executed cells, 36 tests, all 50 downloaded hashes, 677 metric comparisons and nine checkpoint loads verified; member confirmation required |

| 2026-12-04 | Juraiz | experiments and validation | Executed approved width synthetic preflight and all nine formal T4 training runs; saved notebooks and artefacts | PR #20; preflight `999d036dbb6aacc86833d0377c38f03e14`; training `913e0ce55926c8af07bd825dcfd81feb210b3263`; run `20261204T053754745235Z` | 23/23 tests, nine formal runs and 46 hashes verified; member confirmation required |
| 2026-12-04 | Juraiz | validation / reproducibility | Resolved Drive mounting failure and executed independent matched T4 width checkpoint restoration; saved audit outputs | PR #20; `cf3eff2cef47aa8e065163db5a8cecf01143f111`; run `20261204T081055992082Z-30c272b6` | Nine exact restorations and 14 audit hashes verified; member confirmation required |

| 2026-12-04 | Juraiz | validation / reproducibility | Executed and saved E1 evaluation-only verification in Colab | PR #25; `8d9d0cc6da758e562d370187afbd6d90c9ee2ea9` | Four unchanged executable cells, 19 pinned files, 23 tests, 23 original hashes and missing-release rejection verified; member confirmation required |

| 2026-12-04 | Shamha | validation / integration | Executed combined E4 results reproduction and synthetic preflight and saved both notebooks with outputs | `validation/Exercise_4_Results_Verified.ipynb` (blob `9f49e39be4f4663c5dbced5cac63bc56efbf7858`); `validation/Exercise_4_Preflight_Verified.ipynb` (blob `14c059a274fca0fbed3b013f94ba4ecff2e67099`) | Six unchanged executable cells each except MODE; 36 tests, six smoke checks, completion outputs verified; fresh runtime and exported hashes pending; member confirmation required |

| 2026-12-04 | Juraiz | validation / reproducibility | Executed and saved portable E1 original-results and fresh CPU preflight notebooks, merged PR #30 | PR #30; `485bc13f2809b4172841d4c335a1256868540bb4`, `eb6fd79e69013066cdae5b9cabd2893681a1e159`; merge `fe528e30afa560187bdb6ae612aa080079d18b4e` | Both saved execution modes verified; 23 tests and two synthetic fits passed; member confirmation required |

Categories: implementation, experiments, validation, analysis, writing, integration, review. Track effort where useful; review workload at milestones and rebalance fairly.


### E2 portable task evidence — member confirmation pending
Shamha's allocated E2 work now has a tested portable candidate, original checkpoint bundle and verification handover (`docs/EXERCISE_2_PORTABLE_HANDOVER.md`). These records establish task outputs, not personal execution or individual contribution claims. Each member must confirm their actual implementation, experimental, analytical, writing and review contributions before the final declaration.

### E3 development evidence — 2026-12-05 (member confirmation pending)

| Date | Member | Category | Actual contribution | Evidence (commit / notebook) | Reviewer / verification |
|---|---|---|---|---|---|
| 2026-12-05 | Amandi | implementation / validation | Integrated dropout CNN and executed environment and synthetic model checks; saved outputs | `5bef025`; `validation/Amandi_E3_Environment_Check.ipynb`; `validation/Exercise_3_Dropout_Model_Check.ipynb` | Saved evidence and commit inventory; member confirmation required |
| 2026-12-05 | Amandi | implementation / validation | Integrated training-only augmentation helper and executed synthetic isolation/configuration checks | `ca4c26f`; `validation/Exercise_3_Augmentation_Check.ipynb` | Saved evidence and commit inventory; member confirmation required |
| 2026-12-05 | Amandi | validation / reproducibility | Executed regression notebook, corrected missing archive dependency, saved successful logs and XML reports | `731c0f2`; `validation/Exercise_3_Regression_Check.ipynb`; `validation/evidence/E3_REGRESSION/` | 12 E3 and 48 total passing tests recorded; member confirmation required |
| 2026-12-05 | Amandi | implementation / validation | Integrated experiment runner and portable notebook; executed two synthetic fits and preserved outputs and checkpoints | `165c6c4`; `validation/Exercise_3_Notebook_Preflight.ipynb`; `validation/evidence/E3_NOTEBOOK_PREFLIGHT/` | Saved execution, four epoch rows, two selections; member confirmation required |
| 2026-12-05 | Amandi | reproducibility | Applied scoped Git attributes, restaged evidence and verified committed tree against staged archive | `8d06771`; tree `c50a8aa690a90fa0ccac661a8bab3f8045b74e0c` | 18 evidence checksums and both 30-entry source manifests match; member confirmation required |

No formal E3 CIFAR-10 training, held-out evaluation, assessed findings, report integration or peer review is claimed here. Confirm personal implementation decisions and understanding before final contribution declaration.

### E3 B1/B2 verification — 2026-12-05 UTC
- Amandi confirmed on 2026-12-05 that the five preceding E3 development contribution entries accurately reflect her actual work.
- Amandi (integration / validation): applied B1 runner update, executed Colab preflight, preserved regression and synthetic run evidence, committed and exported snapshot `1074caf`; 55 tests and two synthetic fits recorded.
- Amandi (validation / reproducibility): executed independent B2 restoration notebook in Colab and exported evidence; four checkpoints and eight views reproduced exactly, without retraining. Evidence: `validation/Exercise_3_B2_Checkpoint_Verification.ipynb` and `validation/evidence/E3_B2/` (commit pending).
- New contribution entries require member confirmation. No formal training, held-out evaluation, peer review or assessed report writing claimed.

### E3 B3A verification — 2026-12-05 UTC
- Amandi confirmed the B1/B2 contribution entries accurately reflect her actual work.
- Amandi (integration / validation): applied the provenance helper/test update, checked protected files and historical snapshot hash, executed the B3 Colab notebook and exported deterministic verification evidence. Recorded 63 passing tests, 12 synthetic fits and six passing repeat pairs. Evidence: `validation/Exercise_3_B3_Determinism_Check.ipynb`, `validation/evidence/E3_B3/` (commit pending). New entry requires member confirmation. No formal training, official test evaluation, peer review or assessed report writing claimed.

### E3 B3B verification — 2026-12-06 UTC
- Amandi confirmed the B3A contribution entry accurately reflects her actual work.
- Amandi (validation / reproducibility): executed local provenance export, preserved failed attempt, checked Git configuration and retried with temporary line-ending settings; executed independent Colab provenance notebook and exported verification evidence. Evidence: `validation/Exercise_3_B3B_Provenance_Check.ipynb`, `validation/evidence/E3_B3B/`. Recorded 248 verified files and six rejection checks. New entry requires member confirmation. No formal training, official evaluation, peer review or assessed writing claimed.

### E3 B4.1 verification — 2026-12-06 UTC
- Amandi confirmed her B3B contribution entry accurately reflects her actual work.
- Amandi (validation / reproducibility): checked feature branch and committed archive digest, executed B4.1 GPU environment notebook in Colab, recorded package inventory and dependency issue, and exported synthetic CUDA compatibility evidence. Evidence: `validation/Exercise_3_B4_1_GPU_Environment_Check.ipynb`, `validation/evidence/E3_B4_1/`. New entry requires member confirmation. No formal training, official evaluation, peer review or assessed writing claimed.

### E3 B4.2 verification — 2026-12-06 UTC
- Amandi confirmed her B4.1 contribution entry accurately reflects her actual work.
- Amandi (validation / reproducibility): verified feature branch and committed source archive digest, executed the B4.2 Colab training-only dataset preparation notebook and exported dataset inventory and verification evidence. Evidence: `validation/Exercise_3_B4_2_Data_Preparation_Check.ipynb`, `validation/evidence/E3_B4_2/`. New entry requires member confirmation. No formal training, official evaluation, peer review or assessed report writing claimed.

### E3 B4.3 verification — 2026-12-06 UTC
- Amandi confirmed her B4.2 contribution entry accurately reflects her actual work.
- Amandi (validation / reproducibility): checked feature branch and source snapshot digest, executed preprocessing verification in Colab, reported the initial Cell 3 assertion failure, executed the corrected notebook and exported evidence. Evidence: `validation/Exercise_3_B4_3_Preprocessing_Check.ipynb`, `validation/evidence/E3_B4_3/`. New entry requires member confirmation. No formal training, official evaluation, peer review or assessed report writing claimed.

### E3 B4.4 verification — 2026-12-06 UTC
- Amandi confirmed her B4.3 contribution entry accurately reflects her actual work.
- Amandi (validation / reproducibility): checked feature branch and committed snapshot digest, executed B4.4 real-data GPU smoke notebook in Colab, and exported optimisation, evaluation, checkpoint and dependency evidence. Evidence: `validation/Exercise_3_B4_4_GPU_Smoke_Check.ipynb`, `validation/evidence/E3_B4_4/`. New entry requires member confirmation. No formal training, official evaluation, peer review or assessed report writing claimed.

### E3 B4.5 verification — 2026-12-06 UTC
- Amandi confirmed her B4.4 contribution entry accurately reflects her actual work.
- Amandi (validation / reproducibility): reported the Drive authentication failure and repeated the isolated authentication check; executed revised local-storage write notebook, downloaded the payload and receipt, verified both SHA-256 values on Windows, executed recovery notebook and exported compact recovery evidence. Evidence: `validation/Exercise_3_B4_5_Storage_Write_Check.ipynb`, `validation/Exercise_3_B4_5_Storage_Recovery_Check.ipynb`, `validation/evidence/E3_B4_5/`. New entry requires member confirmation. No formal training, official test evaluation, peer review or assessed report writing claimed.

### E3 B5.1 preparation — 2026-12-06 UTC
- Amandi confirmed her B4.5 contribution entry accurately reflects her actual work.
- B5.1 contribution entry pending actual member execution and confirmation; no new implementation, training, evaluation or peer-review contribution attributed here.

### E3 B5.1 verification — 2026-12-06 UTC
- Amandi (integration / validation): integrated the candidate package on her feature branch, checked file inventory and Git attributes, committed and pushed the candidate, executed the Windows provenance exporter and checksum commands, reported the Colab upload filename mismatch, and executed the successful Colab audit and exported its evidence. Evidence: commit `688b52d`, `validation/Exercise_3_B5_1_Provenance_Audit.ipynb`, `validation/evidence/E3_B5_1/`. Entry requires member confirmation. No formal training, official evaluation, assessed writing or peer review claimed.

### E3 B5.2 preparation — 2026-12-06 UTC
- Amandi confirmed her B5.1 contribution entry accurately reflects her actual work.
- B5.2 member contribution pending actual integration and execution; no new member implementation, verification or formal training contribution attributed here.

### E3 B5.2 verification — 2026-12-06 UTC
- Amandi (integration / validation): integrated the B5.2 candidate, checked Git inventory and attributes, committed and pushed it, exported committed provenance and checked Windows digests, executed the synthetic write notebook and verified the downloaded run ZIP and receipt on Windows. Reported the recovery Cell 2 syntax failure, applied the summary-writing correction, executed the successful recovery notebook and exported compact evidence. Evidence: candidate `0144514`, `validation/Exercise_3_B5_2_Durable_Write_Check.ipynb`, `validation/Exercise_3_B5_2_Durable_Recovery_Check.ipynb`, `validation/evidence/E3_B5_2/`. Entry requires member confirmation. No formal training, official evaluation, assessed writing or peer review claimed.

### E3 B5.3 preparation — 2026-12-06 UTC
- Amandi confirmed her B5.2 contribution entry accurately reflects her actual work.
- B5.3 member integration and execution contributions remain pending; no new training, evaluation or peer-review contribution attributed.

### E3 B5.3 verification — 2026-12-06 UTC
- Amandi (integration / validation): integrated and committed the candidate, checked Git attributes and inventory, exported provenance and checked Windows digests, issued the synthetic permit, verified duplicate and premature reservation rejection, executed Colab regression and synthetic export/recovery, checked Windows download hashes, acknowledged seed 42 and verified next seed 123 reservation. Evidence: candidate `96b1954`, `validation/Exercise_3_B5_3_Safeguards_Check.ipynb`, `validation/evidence/E3_B5_3/`. Entry requires member confirmation. No formal training, official evaluation, assessed writing or peer review claimed.

### E3 B5.4 preparation
- Amandi confirmed her B5.3 contribution entry accurately reflects her actual work. B5.4 execution and verification contributions remain pending.

### E3 B5.4 readiness verification — 2026-12-06 UTC
- Amandi integrated and committed the readiness candidate, exported provenance, checked Windows digests, executed the three-cell T4 readiness notebook, saved the executed notebook and verified the downloaded evidence checksum. Entry requires member confirmation. No formal training, official evaluation or peer review claimed.

### E3 formal experiments and correction work — 2026-12-06

| Member | Category | Recorded activity | Evidence / confirmation |
|---|---|---|---|
| Amandi | Experiments / integration | Executed six formal training runs in Colab, exported evidence and acknowledged Windows ledger; training archive snapshot supplied | Six original ZIPs, receipts, permits and acknowledgements under `results/training/E3_REGULARISATION/formal_campaign/`; archive integrity verified |
| Amandi | Evaluation / evidence preservation | Executed six selected-model official test evaluations, preserved original export and recovered executed notebook | `Exercise_3_test_evaluation.ipynb`, `E3_TEST_RESULTS_wv3tzaex.zip`; formal group release not verified, acceptance pending |
| Amandi | Validation | Reported independent restoration and matching rounded clean-training and validation accuracies | Colab output and reported values; full metric verification ZIP pending |
| Amandi | Analysis / integration | Coordinating comparative validation analysis, portable notebook and draft PR #36 | Prepared aggregate, figures and notebook available; member to confirm actual review, integration and understanding before attributing final writing or verification |

Historical B5.4 contribution confirmed by Amandi as recorded in conversation; newer entries require member confirmation for final declaration. No unsupported personal authorship, completed report integration, peer review or post-test decision certification claimed. No further formal training or repeated official evaluation authorised.
- 2026-12-06 — Juraiz executed approved original-checkpoint E1 official test evaluation in matched T4 Colab, saved eight-cell execution and result ZIP; independently verified export and numeric checks recorded in `results/test/E1_MLP/20261203T191855404613Z/VERIFICATION.md`. Confirm actual contribution statement before submission.

- 2026-12-06 — Shamha executed the authorised original CNN checkpoint official evaluation, saved execution and exported evidence; PR #41 merged, audit documented in `docs/EXERCISE_2_OFFICIAL_RESULTS_HANDOVER.md`. Member confirmation required.
- 2026-12-07 — Shamha executed and saved E2 matched official replay and synthetic preflight on PR #43; 15 code cells each, 23 tests, no new held-out inference. Saved execution review documented in `docs/SHAMHA_E2_E4_CLOSURE_AUDIT.md`. Member confirmation required; no claim of final ZIP approval.

- 2026-12-07 — Shamha prepared guarded final packaging builder, historical E3 protocol recovery, partial V4 six-case audit and E1/E2/E4 source-navigation improvements (PRs #49 and #52). Amandi consolidated E3 notebook (PR #47); Juraiz resolved safe-mode/acceptance/package-relative integration and independently executed both CPU modes, documented 107 outer and 15 inner output hash checks and 81 numerical checks. Actual contributions subject to member confirmation. No claim of final ZIP audit or approval.

- 2026-12-07 — Shamha executed corrected final guarded build and clean CPU eight-mode audit in Colab after PRs #57/#55 merged; saved and supplied build, candidate and execution archives. Actual evidence records 69 shared tests, 118 executed cells, 333 output hash checks, 378 numerical comparisons; independent archive readback documented in `docs/SHAMHA_FINAL_CLEAN_EXECUTION_PASS_2026-12-07.md`. Confirm member contribution declaration before final submission; no new formal training, held-out evaluation or group submission approval claimed.
