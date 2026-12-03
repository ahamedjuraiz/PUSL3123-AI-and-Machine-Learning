# Exercise 1 — final experiment preparation
Owner: Juraiz. Status: implemented, runtime preflight pending. Prepared 2026-12-03.

## Assessment contract and evidence map
Source: PUSL3123 assessment brief 2026–27, printed p. 4 (Exercise 1, 13 marks), pp. 5–6 (submission), marking scheme Table 3. The highest rubric band starts at 70%; no predicted grade.

| Requirement | Evidence in notebook | Gate |
|---|---|---|
| Three trainable layers | Sections 1, 6; src/mlp.py and tests/test_mlp.py | PASS for existing tested architecture; new notebook execution NOT CHECKED |
| Activation, loss, optimiser | Sections 1, 2, 7; ReLU, raw logits, cross-entropy, proposed Adam | PASS design; common settings not frozen |
| PyTorch preprocessing, training, evaluation | Sections 3–8; pinned shared source, exact split, train-only statistics, checkpoint restoration | PASS design; formal run NOT CHECKED |
| Report training and test performance | Sections 7–9; selected_metrics.csv, aggregate_metrics.csv, formal CSV | NOT CHECKED — no official test run |
| Present training and validation loss plots | Section 9; PNG 300 dpi and SVG, mean ± sample SD, individual histories | NOT CHECKED — render and inspect actual figures |
| Reproducible code and dependencies | Source snapshot hashes, integrated tests, environment, this file and requirements | NOT CHECKED — execute notebook on target environment and audit |

## Reproduction
- Open notebooks/Exercise_1_MLP_Final.ipynb on the feature-mlp-final branch in Colab. Default MODE = "preflight", APPROVAL = None. Run all cells; expect 20 integrated tests and two tiny synthetic seed runs. The preflight does not download CIFAR-10 or evaluate any actual test images. Save executed outputs on the same branch. Verify the printed run summary and figure readability. Preflight artifacts are local to the runtime; the notebook retains visible outputs.
- The existing E1 pilot is preserved in notebooks/Exercise_1_MLP.ipynb and results/pilots/E1_MLP/; never overwrite its evidence with synthetic data.
- Local: create a clean Python environment with a compatible torch/torchvision pair; install requirements.txt and requirements-exercise1.txt plus Jupyter. Open the final notebook and run all cells from a fresh kernel. The original pinned project versions and the observed Colab versions differ; exact final dependency lock is pending. The pilot used Python 3.13.16, torch 2.14.1+cu130, torchvision 0.29.1+cu130, numpy 2.4.6, PyYAML 6.0.3, pytest 8.4.2, matplotlib 3.10.0, Tesla T4. Do not silently change a package pair. Record actual runtime versions.
- Only after verified CNN pilot/integration and group agreement: populate APPROVAL using the documented frozen protocol, exact split, approved seeds/epochs, source revision, explicit held-out approval. Re-pin if source changes, set MODE = "final", run from a fresh kernel. The current manifest is deliberately None. The gate is procedural, not access control.
- All approved seed checkpoints must be selected using validation before held-out evaluation. Export actual formal CSV only after the entire run completes; verify rows against histories, checkpoints and environment before importing into experiment_results.csv. Keep test results out of model selection.

## Report planning and analysis
Provisional E1 budget 700 words. Suggested balance: method/architecture 200; evidence/curves 170; critical analysis and limitations 330. Adjust when actual results exist. Use final evidence, not pilot values. Report individual seeds and mean/sample SD, clean train/test gap (percentage points), loss trajectories, selected epochs, parameter count and measured training time. Explain alternative interpretations of divergence between validation loss and accuracy; do not assert calibration or causality without evidence. Matched E2 comparison belongs principally in Exercise 2 to avoid repetition. Literature/source evidence in evidence-ledger.csv; referencing style remains unconfirmed.

## Quality gates
Content (60%): final empirical results, comparative interpretation and uncertainty NOT CHECKED.
Presentation (20%): precise figure labels and metric units implemented; rendered figures and report integration NOT CHECKED.
Code (20%): existing MLP pilot and shared tests passed; new final notebook JSON/read-back and pinned file inventory checked; full preflight, formal run and clean reproduction NOT CHECKED.
Integrity: no invented results, no official test evaluation, protocol approval absent. Existing pilot preserved. Group approval and final audit required.

## 2026-12-04 approved baseline training handover
PR #9 was merged at `f0ac92cb845419bec4b9bdc39bba0f3793933af9`; the passing preflight remains preserved at `426b3c1a7cf609e3e6cc1f329a96aae2f12cd278` (20/20 tests, two synthetic runs). The common baseline approval was reported by Juraiz and recorded in EXPERIMENT_PROTOCOL.md and configs/baseline.yaml. On `feature-mlp-training`, the notebook now defaults to `MODE = "train"`, with 10 epochs, seeds 42/123/2026, Adam 0.001, batch size 128 and the frozen split. Select T4 GPU in Colab, run all cells, authorise Drive and save notebook outputs to the same branch. Real-data training and validation only; the new train mode has not yet been executed. The run directory under MyDrive/PUSL3123-ML-Coursework/final/E1_MLP/ retains selected checkpoints, digests, histories, settings, metrics and figures for later evaluation without retraining. Do not enable final mode or held-out evaluation until E3/E4 condition choices and the test release are recorded. No formal test metrics or final ledger rows yet.
