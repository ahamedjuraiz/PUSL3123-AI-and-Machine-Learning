# PUSL3123 — pre-release submission candidate

> **Integration update (6 December 2026):** PR #41 merged at `c1dfd1d4da61333d72d113668f15bc0a778c0d0a`; the original E2 official results are complete. This document preserves the historical pre-release candidate scope. Do not repeat E2 evaluation. The pre-release builder intentionally refuses the populated official-results registry on current main; a separate final builder and clean extracted-package audit are required. E1 official results and E3 acceptance remain pending verification.

**NOT FOR SUBMISSION.** This staging package reproduces development results only. E3 integration and acceptance of its existing test results, the separate group release, official E1/E2 test evaluation, final report/ZIP validation and team approval remain open. This package neither authorises nor contains official test results. Do not rename it to a final submission without completing the gates below.

## Four coursework notebooks

| Exercise | Notebook | Default mode |
|---|---|---|
| 1 | `notebooks/Exercise_1_MLP_Submission.ipynb` | `reproduce_results` |
| 2 | `notebooks/Exercise_2_CNN_Portable.ipynb` | `reproduce_results` |
| 3 | `notebooks/Exercise_3_Regularisation.ipynb` | `reproduce_results` |
| 4 | `notebooks/Exercise_4_Width_and_Depth.ipynb` | `reproduce_results` |

All notebooks preserve the historical numerical evidence. E1/E2/E4 carry pinned inputs; E3 needs the local `src`, `configs`, frozen `EXPERIMENT_PROTOCOL.md`, original E2 development CSVs and the complete six-run `results/training/E3_REGULARISATION/formal_campaign/` directory (receipt, permit, acknowledgement and ZIP per run). Keep these files at their original relative paths and preserve bytes/line endings. Do not edit the frozen protocol or original selected/epoch/aggregate E2 CSVs to add test results; record official metrics separately. Never replace the original experiment evidence with synthetic output.

`results/training/E2_CNN/20261203T192959262391Z/` contains the original CNN development CSVs. `checkpoints/20261203T192959262391Z/` contains the complete verified original CNN bundle. The original MLP bundle must be added by Juraiz at `checkpoints/20261203T191855404613Z/`, verifying its expected archive SHA-256 `3722dbb3e713a54571939ddc36b8e6900a59bb60b5f19fc92fbf66f0f1b9c4a8` and all 23 original files. The candidate builder accepts that bundle when available; absence is reported explicitly. The registry is the unchanged reviewed development snapshot, not a release or a complete official-results registry.

## Common CPU environment

Use Python 3.13.5 (observed local version). Create a new environment and install the compatible CPU pair separately from the remaining pinned packages:

```bash
python -m venv .venv
# Linux/macOS: source .venv/bin/activate
# Windows PowerShell: .venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
python -m pip install --index-url https://download.pytorch.org/whl/cpu torch==2.10.0+cpu torchvision==0.25.0+cpu
python -m pip install -r requirements-portable-cpu.txt
python -m pip check
python -m ipykernel install --user --name pusl3123-cpu --display-name "PUSL3123 CPU"
python -m pytest -q
python -m pip freeze > ../pusl3123_cpu_resolved.txt
```

Use the same environment for the notebook kernel (an existing Jupyter frontend or `nbclient`). This pin set records compatible installed versions, including pandas and Pillow; it is not a claim of a clean install from scratch. The original GPU environment is separately recorded in `requirements-colab-observed.txt`: match the recorded Tesla T4/CUDA 13.0, PyTorch/torchvision and numerical packages before formal training or approved baseline evaluation. E3 used pandas 2.2.3 in the observed Colab environment. Do not mix the CPU and historical GPU requirements. Retain the full resolved lock, pip check output and actual runtime versions during the final audit.

## Run safely

1. Verify `sha256_manifest.json` against extracted bytes before execution. Compare exact relative path inventory. The candidate manifest excludes only itself; do this before creating environment or output files.
2. Open the notebooks from the package root or `notebooks/` directory. Use a fresh kernel for every notebook and every mode. Run the default `reproduce_results` mode in each. E3 discovers the local root from the current directory or its parent; keep its external output location outside the package. Its output path is printed on completion. For E1/E2/E4 preserve the separate output directories, never overwrite originals.
3. Run `preflight` independently in another fresh CPU kernel for each notebook. This uses synthetic data only. `train` is an optional separately approved reproduction route, not needed merely to recreate figures. E3's future campaign requires provenance and a new permit; do not rerun its six completed runs. Never change model choices based on any test result.
4. Use a separately obtained official CIFAR-10 archive only for the explicit real-data workflows, not the default or synthetic modes. Dataset archive SHA-256 `6d958be074577803d12ecdefd02955f39262c83c16fe9348329d7fe0b5c001ce`. No private Drive mount, credentials, dataset or unaccepted test ZIP is required/included for the candidate development modes.
5. Evaluation remains locked. For E1 set `ORIGINAL_RUN_DIR`, for E2 set `ORIGINAL_RUN_PATH` to the appropriate extracted original folder; supply the actual recorded group release and official archive only after authorisation. Use the corrected portable evaluators, not archived evaluation-only notebooks. E3 `evaluate` presents its original test export only after the real group release and explicit acceptance of the existing results; it does not recompute inference. E4 uses validation only. Never repeat an official evaluation solely for packaging.

## Final-stage gates — not satisfied by this candidate

- Finish and technically accept PR #36, verify the E3 full-precision real-data restoration evidence, record and resolve the test-release deviation and independently verify the actual group decision. Preserve all original evidence; no retroactive release or invented approval.
- Only after release: evaluate the three original MLP and three original CNN checkpoints; verify per-seed and aggregate metrics and the 10,000-image test sample counts. Share the single verified CNN baseline with E3. Include the accepted E3 export and decision records only if explicitly approved. Integrate accepted official result tables in separate result directories and the report, without altering frozen development files.
- Add the verified MLP bundle; reconcile the final four-notebook source, exact dependency lock, evidence paths and final README. Include required evaluation and training logic; preserve the separate historical record outside the ZIP. Do not include CIFAR-10 archives, private credentials, duplicate notebooks, unaccepted test data, virtual environments or caches.
- Build a separately named final ZIP only after all prerequisites, extract to a clean directory, install dependencies from scratch, run all four default modes and synthetic preflights, verify manifests/metrics/plots against the report and actual official results, and record actual execution environment and outputs. Record limitations, including whether optional full GPU reproduction was undertaken; no repeat test inference to verify packaging.
- Complete the 3,000-word PDF (excluding references and individual contributions), confirm actual member contributions, visual/citation audit and group approval. Confirm exact module-specific submission and referencing requirements. Only then may the group approve the final deliverables.
