# Exercise 4 depth experiment proposal — ML-007B
Owner: Shamha. Status: PROPOSED — awaiting group approval; no implementation or experiment execution authorised by this document.

## Objective and relation to the brief
Compare three increasing CNN depths, under the frozen common training protocol, reporting validation accuracy, training loss, trainable parameter counts and learning trajectories. Explain capacity, optimisation and overfitting using measured evidence. The project audit in PR #13 (docs/QUALITY_AUDIT_2026-12-04.md, commit 3d9da2462c8bb91d0c1fea2022e5f631338680f6) describes a candidate matching this design and states that E4 requires six labelled width/depth variations overall and no official test accuracy. The original brief could not be retrieved independently during this preparation; confirm the exact wording and baseline-reuse interpretation with the group before execution.

## Three conditions (analytical counts, not runtime-verified)
| ID | Convolutions | Total trainable layers | Channels | Trainable parameters |
|---|---:|---:|---|---:|
| E4-D2 | 2 | 3 | 32, 64 | 60,362 |
| E4-D3 | 3 | 4 | 32, 64, 64 | 97,290 |
| E4-D4 | 4 | 5 | 32, 64, 64, 64 | 134,218 |

Input 3×32×32. First 3→32 convolution (3×3, stride 1, padding 1, bias), ReLU, 2×2 max pool (stride 2) yields 32×16×16. Second 32→64 convolution with same kernel/stride/padding and ReLU. Insert zero, one or two 64→64 convolution/ReLU pairs **before** the second max pool, matching the candidate in the audit. Second pool yields 64×8×8 in all conditions. Flatten then Linear(4096,10) gives raw logits. No dropout, augmentation, batch normalisation, weight decay or softmax. Exactly two pooling operations and the same classifier dimensions in every depth condition. E4-D2 is architecturally identical to frozen E2, not a new model.

Parameters: first conv (3×3×3+1)×32=896; second (32×3×3+1)×64=18,496; classifier (4096+1)×10=40,970. Each additional 64→64 conv contributes (64×3×3+1)×64=36,928. Count bias and weight tensors once; check actual PyTorch counts and shapes before execution. Increasing depth necessarily increases capacity, compute, receptive field and nonlinear transformations; these are limitations of interpreting depth alone, not independent interventions. Do not change channel widths, kernel size or classifier size to compensate.

## Frozen controls
Use exact shared split ID 6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f, training-only normalisation, 45,000 training / 5,000 validation images, seed 42 for split; run seeds 42, 123, 2026; Adam, lr 0.001, weight decay 0.0, cross-entropy on raw logits, batch 128, 10 epochs per seed, deterministic setting, loader workers 0, no augmentation. Prefer Tesla T4 and matching environment; record differences. Select earliest checkpoint attaining maximum validation accuracy; retain full 10-epoch curves. No official test access for E4. Do not select architecture or modify settings based on held-out results.

## Baseline reuse decision (requires explicit approval)
The completed verified E2 run 20261203T192959262391Z, merged PR #12, has three seeds, matching split/settings and architecture. Reuse those observations as E4-D2 only if the brief permits and all exact controls/source provenance are checked; explicitly label the reused reference and cite identical run IDs. This yields six new seed runs (60 epochs) for two deeper conditions. If separate runs are required, execute all three labelled conditions (nine seed runs, 90 epochs). Never count reused observations as independent repeats; width owner must apply the same policy. Do not change the already frozen E2 baseline. No reuse decision is claimed.

## Implementation and QA plan (after agreement)
1. Use a separate depth model module (e.g. src/models/depth_cnn.py) or approved shared factory; keep src/models/cnn.py unchanged. Implement 2/3/4 convolutions, exactly two pooling operations, fixed classifier, no extra trainable layers.
2. Add tests covering input/output/feature shapes, exact layer counts, parameter counts, invalid depth, finite backward/optimiser update and equivalence of the D2 reference to E2 given identical weights. Test deterministic seed behaviour using the shared loader. Run the full integrated suite after PR #13 changes are merged; do not hardcode obsolete total test count.
3. Build the Exercise 4 notebook in coordination with Juraiz's width section; isolate condition definitions and outputs. Synthetic preflight then real training-only runs after group approval; pin approved code and config, retain exact source and split digest. Record dependencies, seed, condition, full histories, selected epochs, checkpoint hashes, runtime, environment and failures. Do not call held-out evaluation.
4. Compare per-condition selected validation accuracy and selected training loss, plus fixed epoch-10 values and full epoch curves (mean ± sample SD over n=3); compare parameter counts and compute/time if measured. Plot validation accuracy and training loss by epoch with consistent scales; plot depth/parameters against validation accuracy. Report uncertainty, training/validation divergence and possible optimisation/capacity effects without claiming significance or causality from three seeds on one split.
5. Save evidence separately under results/training/E4_DEPTH/<run_id>/ (plus verified Drive checkpoint artefacts). Record three explicit depth labels alongside three width labels in combined report/notebook. Keep formal rows separate until verified. Report budget: 300 words provisional, graphs/tables integrated with width; all findings must derive from actual outputs.

## Approval and handover
Shamha proposes these three conditions; Juraiz and Amandi confirm depth choices, exact baseline reuse policy and comparability with width/regularisation experiments. Record the actual decision in EXPERIMENT_PROTOCOL.md and machine-readable frozen condition config before real runs. This proposal does not release held-out evaluation. PR #13 audit/helper validation and E3/E4 choices remain outstanding. No implementation, tests or results claimed.
