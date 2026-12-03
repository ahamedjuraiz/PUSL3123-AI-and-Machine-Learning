# Reproduction environment
The historical requirements.txt / README installation pins are not identical to the actual Colab environments. Do not claim they are the exact environment of the recorded results. Preserve them as historical development instructions until a clean installation is tested.

Observed approved E1 training environment (run 20261203T191855404613Z):
- Python 3.13.16, Tesla T4, CUDA 13.0
- torch 2.14.1+cu130; torchvision 0.29.1+cu130; numpy 2.4.6; PyYAML 6.0.4; pytest 8.4.2; matplotlib 3.10.0.
- E1/E2 matched pilots recorded PyYAML 6.0.3; this is a minor observed dependency deviation, not evidence of changed numerical training semantics. Record actual environment for each run, and match E1 approved run as closely as practical. Do not automatically replace compatible Colab CUDA packages with CPU wheels.
- The source snapshot includes exact split indices, model definitions and training helpers. Use pinned source and verify hashes; retain source and result files in the ZIP. For local reproduction use a compatible documented torch/torchvision pair from the appropriate wheel index and test all notebooks on a fresh environment. Do not imply installability of a Colab wheel from arbitrary PyPI pins.

## Held-out evaluation after release
The new src/heldout_baseline.py reads existing baseline run directories (including seed histories, checkpoint files, preprocessing and split) without training. It requires the original approval JSON (E1 recovered sidecar from PR #10; E2 approval.json), validates checkpoint bytes, checks all selections, and requires a separate released group decision binding each run's selection manifest digest. Run with --verify-only before release; it opens no dataset. For example from the repo root:
```bash
python -m src.heldout_baseline --exercise 1 --run-dir /path/to/20261203T191855404613Z --data-root /path/to/cifar10 --output-dir /path/to/e1-test-results --approval /path/to/approval_recovered.json --verify-only
```
A release is not supplied here. After E3/E4 choices are frozen, record status RELEASED, approved_by (all three), decision_reference, condition_config_reference, all_condition_choices_frozen true, and approved_runs mapping exact run IDs to canonical selection SHA-256 printed by verify-only. Pass the real --release file, omit --verify-only and add --download only if needed. Test execution must be separately approved; do not construct a release from the example alone. Use a unique, separately recorded output directory and no repeated test-guided selection. All original training artifacts remain immutable. Test path has not been executed; verify on synthetic data and actual saved checkpoints before any release. Final submission notebooks must integrate the evaluation stage and produce the exact reported results; standalone helper is not a replacement for four complete notebooks.

## Submission gate
- Run all four appropriately named notebooks from a fresh extracted ZIP with no private GitHub or Drive dependency (provide necessary paths/artifacts or regenerate with approved settings).
- Verify generated metrics against the report and actual saved run evidence, record runtime versions, and document any deviation.
- Keep development notebooks, historical attempts and private Drive references in the repository, not as extra exercise notebooks in the submission ZIP.

## Follow-up — observed matched E2 training
E2 run 20261203T192959262391Z reports Python 3.13.16, torch 2.14.1+cu130, torchvision 0.29.1+cu130, numpy 2.4.6, PyYAML 6.0.4, pytest 8.4.2, matplotlib 3.10.0, Tesla T4/CUDA 13.0, matching E1 approved training. Use requirements-colab-observed.txt as a record of installed package versions, not a guarantee that wheels are installable in every environment. Check actual versions on each run. Original requirements.txt remains historical; final clean-install validation remains mandatory. No new dependency versions inferred.

## Isolated CPU installation candidate (not yet validated)
`validation/ML-009_Clean_Install_Preflight.ipynb` creates a new venv with no inherited system packages and installs torch 2.10.0+cpu / torchvision 0.25.0+cpu from the official CPU index, then numpy 2.3.5, PyYAML 6.0.3, pytest 9.0.2 and matplotlib 3.10.8 from PyPI. The versions reflect the observed compatible local Python 3.13 CPU environment, not a verified fresh install. It runs pip check, records installed package versions, runs the 23 integrated synthetic tests against pinned current source and prints the full installed lock. Run in a fresh CPU Colab runtime; failures must be recorded. Local package indexes were unreachable (DNS) during preparation. Do not substitute CPU results for GPU training measurements. Keep historical requirements and actual observed GPU lock distinct; only promote a clean-install candidate after execution. Final four-notebook ZIP reproduction remains a separate gate.

For independent E1 restoration, run `validation/ML-009_MLP_Checkpoint_Verification.ipynb` on a fresh matched T4 runtime. It reads the existing cached training batches and original run directory, verifies the recovered approval and all three checkpoint identities, re-evaluates validation and clean training, checks original file integrity before/after and saves independent audit outputs. No official test access or retraining.
