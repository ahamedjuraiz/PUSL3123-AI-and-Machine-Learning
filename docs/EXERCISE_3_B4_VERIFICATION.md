# Exercise 3 — B4 verification

## B4.1 GPU environment and dependencies
Source commit `cab9fb1eab26588ae7c710a3391873a9132d1344`; archive SHA-256 `c22668b7180f0f2c90ff43543e8b656451193bf4879ebf11241d0d0b81acd9a6`. Saved Colab completion 2026-12-06 02:21:24 UTC. All four non-empty code cells match the prepared notebook, execution counters 1–4, no recorded errors. Eleven required checks passed; global pip check separately failed. Seven evidence hashes independently verified; evidence ZIP SHA-256 `35270f50ba746d5e57371c0c522fa5d619266597a2c63610ab96de171d0b3dea`.

All nine fields compared with the recorded E2 environment match: Tesla T4, Python 3.13.16, CUDA build 13.0, torch 2.14.1+cu130, torchvision 0.29.1+cu130, NumPy 2.4.6, PyYAML 6.0.4, pytest 8.4.2 and Matplotlib 3.10.0. Driver 580.82.07, compute capability 7.5, cuDNN 92801. Deterministic algorithms enabled, warn-only false, cuDNN benchmark false, CUBLAS_WORKSPACE_CONFIG :4096:8; cuDNN deterministic false, matmul TF32 false, cuDNN TF32 true. These additional settings were recorded, not assumed to match the baseline.

Both CNN architectures passed exact repeated synthetic logits, loss and gradients; 60,362 trainable parameters each. Torchvision CUDA NMS passed. No optimiser updates, formal training or CIFAR-10 access. Synthetic losses are not assessed results. Saved evidence review is not independent GPU rerun or proof of full GPU training determinism.

Dependency issue: `ipython 7.34.0 requires jedi, which is not installed.` pip check returned 1. Reviewed as non-blocking for B4.1 because required imports and CUDA probes passed; no package changes requested. Recheck dependencies and runtime before formal training, and retain the failed check. The recorded E2 environment is not an installation lock.

Evidence: `validation/Exercise_3_B4_1_GPU_Environment_Check.ipynb`, `validation/evidence/E3_B4_1/`. Integration and post-commit verification pending. B4.2–B4.5, final runner provenance integration and B5 readiness remain open. Official test evaluation remains locked.

## B4.1 closure
Commit `ebf1694`; prior review recorded 89/89 cumulative committed evidence hashes. Amandi confirmed contribution.

## B4.2 training-only dataset preparation
Source commit `ebf169440d05fe0e61db3b9231c742f4cf2bcb7d`; source archive SHA-256 `9540c6505fffbc9d4eaa5a5da97993051157c7807b9450f3616cc0aac9d11327`. Saved Colab completion 2026-12-06 02:43:50 UTC. Four non-empty code cells match the prepared version, executed counters 1–4 with no recorded errors; one additional empty cell. Seven required checks passed. Evidence ZIP SHA-256 `6b7df73797f460f9777b356b4fa6a9cec37346eb54dee9e8a094c4419c1fa817`; independently verified 6/6 evidence hashes and 264/264 source hashes against committed archive.

Recorded official CIFAR-10 archive size 170,498,071 bytes and SHA-256 `6d958be074577803d12ecdefd02955f39262c83c16fe9348329d7fe0b5c001ce` matched frozen configuration. Existing extraction helper and torchvision training-only loader used; inventory contains five training batches and batches.meta only. Recorded 50,000 images, shape (50000, 32, 32, 3), uint8, 5,000 per class; sample tensor (3, 32, 32), finite and within [0,1] check passed. No formal training, test extraction or deserialisation recorded. The archive itself contains the held-out batch; it was not extracted by the preparation workflow.

CPU environment: Python 3.13.18, torch 2.14.1+cpu, torchvision 0.29.1+cpu, NumPy 2.4.6, PyYAML 6.0.4, Pillow 11.3.0. Review verified saved evidence and code, not an independent download or dataset execution. Detailed split and preprocessing verification remains pending; split_preprocessing_verified is false. Temporary runtime storage is not durable. Integration and committed-byte audit pending.

## B4.2 closure
Commit `838164b`; prior review recorded 95/95 cumulative committed evidence hashes. Amandi confirmed contribution.

## B4.3 frozen split and preprocessing
Source commit `838164b88662683cf0091eadaf71e2bc8edd6557`; source archive SHA-256 `d7e127b92fa0594f658b910b94a2715de8e97828dce468bee2273858d596adb6`. Saved Colab completion 2026-12-06 03:09:57 UTC. Five non-empty code cells match corrected v2 and have no recorded errors. All 14 required checks passed. Uploaded evidence ZIP SHA-256 `befac549e70dadd992abf5e6de648675d5a57d2fecf9a75ca9a9fb8f643b910c`; 10/10 evidence hashes and 272/272 source hashes independently verified. Uploaded ZIP includes an extra executed notebook identical to the separately uploaded notebook; retained once at canonical notebook path, not duplicated in evidence directory.

Initial Cell 3 assertion failed because the verification mock inspected a mutable dataset transform after preparation had replaced it with the evaluation transform. Corrected v2 observes the raw training subset at statistics-call time, retaining the assertion and frozen tolerance. Successful corrected execution recorded; original failed notebook not supplied for this audit. No framework changes required.

Recorded split: 45,000 training, 5,000 validation, zero overlap, full coverage. Training inventory byte-identical to B4.2. Independent and framework channel statistics agree exactly; maximum absolute deviation from frozen rounded statistics 4.412e-11, below 1e-9 tolerance. Both conditions use training-only statistics. Sampled dropout transform produced one distinct image in 12 accesses; augmentation produced 12, with exact reseeded sequence and clean evaluation checks in both conditions. All 18 condition/seed/view loader combinations passed; sampler coverage and first batches verified, not all transformed batches. CPU execution; no formal training or official test access/extraction/deserialisation recorded.

Evidence: `validation/Exercise_3_B4_3_Preprocessing_Check.ipynb`, `validation/evidence/E3_B4_3/`. Review verifies saved outputs and bytes, not independent real-data execution. Dataset summary retains its earlier preparation-stage false split flag; final summary records split_preprocessing_verified true. Integration and committed-byte audit pending.

## B4.3 closure
Commit `e709d48`; 105/105 cumulative committed evidence hashes independently verified. Amandi confirmed contribution.

## B4.4 controlled real-data GPU smoke verification
Source commit `e709d481a12208e589f9483adb632330b35f1ff6`; source archive SHA-256 `de81cc7f2b11409c007168fc06cf467eafd055e34b5206083c9c876aff0d18c4`. Saved Colab completion 2026-12-06 03:28:05 UTC. Five non-empty code cells match prepared notebook, execution counters 1–5, no recorded errors; additional empty cell. All 13 required checks recorded as passed. Evidence ZIP SHA-256 `608156cd2202d3975f42f29d44eff5d65392853e9d2187de6b59e29a2ad49bd8`; 14/14 evidence hashes and 284/284 source hashes independently verified. Training inventory matches B4.3. Evidence inventory is 15 files including manifest (earlier instructions erroneously stated 16 in one sentence).

Tesla T4, Python 3.13.16, torch 2.14.1+cu130, torchvision 0.29.1+cu130, CUDA 13.0, cuDNN 92801; recorded environment deviations empty. Deterministic algorithms true, warn-only false, benchmark false, workspace :4096:8. Global pip check still returns 1 for missing IPython Jedi dependency; non-blocking for this smoke probe, not a clean dependency check or formal approval.

Both conditions use seed 42, 60,362 parameters, two Adam updates, 256 training samples, 256 validation samples and 128 clean-training evaluation samples. Recorded gradient L2 norms: dropout 2.0196058322 and 2.4402830490; augmentation 1.6409523684 and 3.7089833211. Six parameter tensors changed each update. Exact model state, Adam state, restored logits and restored validation metrics recorded in both conditions. These are bounded smoke checks, not formal results. Checkpoint digests match manifest and per-condition metrics. Dataset summary retains preparation-stage split flag false; prior B4.3 final summary records true. Preserve original evidence bytes.

Evidence: `validation/Exercise_3_B4_4_GPU_Smoke_Check.ipynb`, `validation/evidence/E3_B4_4/`. Review verified saved code, outputs and hashes, not independent GPU execution or checkpoint deserialisation. No formal training or official test access recorded. Full training stability and cross-seed determinism not established. Integration and committed-byte audit pending; B4.5 and B5 remain open.

## B4.4 closure
Commit `28ec7a0`; prior review verified 119/119 cumulative committed evidence hashes. Amandi confirmed contribution.

## B4.5 Windows persistent storage and recovery
Source commit `28ec7a0c348734d27f4684911f62a431adb3385d`; archive SHA-256 `edacf4b62349327fac98ee441086568c97777a17ebdfb36921caae9c79733347`. Original Google Drive mount and separate authentication test failed with credential propagation error; exact cause unknown. Revised Local v2 notebooks use manual Windows download/re-upload, not Drive. Attempt `c86faeee788b47f9883e2aee4c373704`. Payload 345,599,689 bytes, 39 files; SHA-256 `4ea8432aafa9a55a3c6430000428fd59c678c6927b2c2d9d31fc514a1291b3ba`. Receipt SHA-256 `61c93d1d5130725f735396473d662978e0565298df13a5380a2e7f703b03d205`. Windows screenshot confirms both digests. Four non-empty code cells in each executed notebook match prepared Local v2 versions; no recorded errors. Each has an additional empty cell.

Saved recovery execution reports all 39 payload hashes verified, previous write marker absent, six permitted training files recovered, 50,000 training images loaded without redownload, two GPU smoke checkpoints restored to CPU with nonempty optimiser states and finite model parameters, and one completed synthetic dropout checkpoint (seed 42, epoch 1) restored from both handled and simulated abrupt-stop states. E3-AUG deliberately interrupted before its second synthetic fit. Duplicate output rejection recorded in write phase. No formal training or official test access recorded. Compressed dataset archive contains the test batch; it was not extracted in the recorded procedure.

Compact evidence ZIP SHA-256 `f898efcf576d0ced4694accc1a119eae1ac2d2fef979c8a9dc818f6c18bed16f`; six files including manifest, 5/5 evidence digests independently verified. Receipt exactly matches original uploaded receipt. All eight partial manifest entries agree with receipt; 15 smoke evidence file hashes and six training-file reference hashes agree with committed B4.4 records. Large payload not supplied for independent audit; recovery and checkpoint deserialisation are supported by saved Colab execution, not independently repeated. Marker absence supports, but alone does not prove, separate runtime termination. Abrupt-stop state simulated, not a real forced termination during active writes. Continuous backup and exact training resumption not verified. Retain payload and original receipt outside Git; no duplicate datasets/checkpoints committed. B5 must establish per-run export and formal runner provenance safeguards. Integration and committed-byte audit pending.

## B4.5 closure
Commit `97b6bfe`; 124/124 cumulative E3 evidence hashes verified from committed snapshot. Amandi confirmed her contribution. The local payload remains outside Git.
