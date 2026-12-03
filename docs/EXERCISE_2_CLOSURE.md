# Exercise 2 closing handover

Owner: Shamha. Status: training and restoration verified; report draft and comparison verified; final held-out evaluation blocked by group protocol. Original assessment brief and coursework report-writing ZIP could not be independently retrieved during this preparation. Requirements below use recorded project brief/rubric and existing literature ledger; check original brief and referencing requirements before submission.

## Evidence and gates
| Requirement | Evidence | Gate |
|---|---|---|
| Three trainable CNN layers | src/models/cnn.py; PR #12 training notebook | PASS |
| Suitable activations, loss, optimiser, controlled partitions/settings | frozen protocol, original run | PASS |
| Training/validation accuracy and loss | 30 epochs, 3 original seeds; verified selected metrics and graphs | PASS |
| Parameter comparison and convolutional feature explanation | matched comparison and working report | PASS for calculations; draft review pending |
| Independent restoration | PR #15, all three CNN checkpoints exactly restored; 8 new hashes | PASS |
| Matched comparison figures | results/comparison/E1_E2/ | PASS — numeric checks, rendered SVG inspection and regeneration tested |
| Official test metrics (E1/E2) | validation/Exercise_2_CNN_Evaluation_Only.ipynb | Verify-only PASS (23/23); actual test mode NOT CHECKED — release pending |
| Critical analysis, report | docs/EXERCISE_2_REPORT_DRAFT.md | Draft of supported findings; final test paragraph, word count and peer/group review pending |
| Submission notebook | notebooks/Exercise_2_CNN_Final.ipynb + auxiliary evaluation-only stage | Preserve original; consolidate into one submission notebook after released evaluation; clean ZIP execution pending |

## Reproduce the comparison
Use the original verified E1 and E2 epoch_metrics.csv and selected_metrics.csv in results/training. Run scripts/compare_baselines.py from the repository root after dependencies are available. The script recomputes summary statistics and renders matched figures; generated figures may differ cosmetically from current SVGs. Verified 30 rows per architecture, all three seeds and selected epochs. Exact script executed locally on Git-blob-matched input copies; regenerated tables agree within numerical tolerance. Committed SVGs were byte-identically reconstructed and visually inspected. See results/comparison/E1_E2/VERIFICATION.md. Error bands are sample SD, not confidence intervals. No test metrics are inferred from validation. No historical training evidence is modified.

## Verify-only notebook
Open validation/Exercise_2_CNN_Evaluation_Only.ipynb on feature-shamha-e2-closure in a fresh Colab runtime. Leave MODE="verify_only" and RELEASE_PATH=None. Mount Drive, run all cells, and save outputs. Expect merged integrated tests to pass, original 25 artifacts to match, CNN selection digest 639f4d398bc859c8609351d238e6338473a03b6d60ff8e38bb3ee3fa149e8af6 and missing release rejected. No dataset opened. The verify-only wrapper passed in the saved notebook at a5f5fc390f0b3220c15822e89f0c8cf0ce1896b8. No repeat is required unless inputs or source change. Actual released evaluation remains unexecuted. Do not overwrite original training or audit notebooks.

## Release and final integration (only after actual group decision)
Record exact E3/E4 conditions and reference reuse policy in frozen protocol; all members explicitly approve held-out release binding the original E1 and E2 selection digests. No new release is created here. After release, use the actual recorded file in evaluation-only mode on the original matched T4 environment. The wrapper calls the merged helper; all checkpoints are checked against validation before test evaluation. Output is separate from originals under final/E2_CNN_heldout/20261203T192959262391Z. Preserve failed attempts and never repeat for test-guided tuning. Verify three 10,000-sample test results, hashes, means/sample SD and clean train–test gaps. Coordinate with Juraiz for E1 evaluation, then update the final ledger, replace the pending test cells and paragraph, and verify final figures, citations and 550-word allocation. Consolidate evaluation and training stages into one executable E2 submission notebook and test the final ZIP without private links. No original evidence, frozen settings or held-out release changed by this PR.
