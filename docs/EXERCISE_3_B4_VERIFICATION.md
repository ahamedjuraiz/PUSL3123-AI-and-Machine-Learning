# Exercise 3 — B4 verification

## B4.1 GPU environment and dependencies
Source commit `cab9fb1eab26588ae7c710a3391873a9132d1344`; archive SHA-256 `c22668b7180f0f2c90ff43543e8b656451193bf4879ebf11241d0d0b81acd9a6`. Saved Colab completion 2026-12-06 02:21:24 UTC. All four non-empty code cells match the prepared notebook, execution counters 1–4, no recorded errors. Eleven required checks passed; global pip check separately failed. Seven evidence hashes independently verified; evidence ZIP SHA-256 `35270f50ba746d5e57371c0c522fa5d619266597a2c63610ab96de171d0b3dea`.

All nine fields compared with the recorded E2 environment match: Tesla T4, Python 3.13.16, CUDA build 13.0, torch 2.14.1+cu130, torchvision 0.29.1+cu130, NumPy 2.4.6, PyYAML 6.0.4, pytest 8.4.2 and Matplotlib 3.10.0. Driver 580.82.07, compute capability 7.5, cuDNN 92801. Deterministic algorithms enabled, warn-only false, cuDNN benchmark false, CUBLAS_WORKSPACE_CONFIG :4096:8; cuDNN deterministic false, matmul TF32 false, cuDNN TF32 true. These additional settings were recorded, not assumed to match the baseline.

Both CNN architectures passed exact repeated synthetic logits, loss and gradients; 60,362 trainable parameters each. Torchvision CUDA NMS passed. No optimiser updates, formal training or CIFAR-10 access. Synthetic losses are not assessed results. Saved evidence review is not independent GPU rerun or proof of full GPU training determinism.

Dependency issue: `ipython 7.34.0 requires jedi, which is not installed.` pip check returned 1. Reviewed as non-blocking for B4.1 because required imports and CUDA probes passed; no package changes requested. Recheck dependencies and runtime before formal training, and retain the failed check. The recorded E2 environment is not an installation lock.

Evidence: `validation/Exercise_3_B4_1_GPU_Environment_Check.ipynb`, `validation/evidence/E3_B4_1/`. Integration and post-commit verification pending. B4.2–B4.5, final runner provenance integration and B5 readiness remain open. Official test evaluation remains locked.
