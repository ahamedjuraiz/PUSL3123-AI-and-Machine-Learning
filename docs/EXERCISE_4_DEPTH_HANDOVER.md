# ML-007B — approved depth implementation and preflight

Owner: Shamha. Status: tested; 13 targeted CPU tests and integrated synthetic preflight passed. Frozen decision: `97bf984ff16ae4abea3cc0b3e9565caf38b1af85`, configs/exercise4_depth.yaml. Source implementation: `cccc5b33a8b6e0cade894bbd0c8b917e0798fea6`. E2 baseline unchanged.

| Condition | Convolutions | Trainable layers | Parameters | MACs per image |
|---|---:|---:|---:|---:|
| E4-D2 | 2 | 3 | 60,362 | 5,644,288 |
| E4-D3 | 3 | 4 | 97,290 | 15,081,472 |
| E4-D4 | 4 | 5 | 134,218 | 24,518,656 |

Fixed feature shape 64×8×8, classifier 4096→10; extra 64-channel convolutions before second max pool. MAC convention: convolution and linear multiply-accumulates per 32×32 image, excludes bias, activation and pooling. Counted analytically and checked with forward hooks. Same-seed D2 produces identical parameters and logits to BaselineCNN. Does not authorise reuse of E2 observations; train D2 separately under frozen policy.

## Verified targeted tests
Local Python 3.13.5, torch 2.10.0+cpu; exact Git object hashes of tested files: baseline 11df0bde04816923eb9c76684fbe1e0fd7d63509, depth ee12a084e54ab95fee13255f1a10a3ad71725b45, test 5c2c669a4b390637e2ab921172093fb9e36175b6. Command: OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 python -m pytest tests/test_depth_cnn.py -q. Output: 13 passed in 3.08s. Counts and MACs checked, D2 equivalence, gradient/weight updates, shapes and invalid arguments. Not a full integrated suite or formal run.

## Colab preflight handover
Open notebooks/Exercise_4_Depth_Preflight.ipynb on feature-shamha-e4-depth. Fresh CPU runtime, Run all. No GPU or Drive needed. Notebook pins 22 source/decision files, runs full current bundled tests (expected 36 = 23 existing + 13 new), verifies frozen architecture/common settings, runs three conditions × two synthetic seeds × two epochs. Check six selected records, twelve epoch records, 30 aggregate rows, four paired seed differences against D2, ten paired-summary rows, three plots (PNG/SVG) and matching manifest. All synthetic data and figures are labelled preflight; never use as actual performance. Save the executed notebook to the same branch. Runtime-local artifacts are not automatically retained; notebook outputs provide the first verification evidence. Preserve failure output and diagnose any mismatch.

## Formal training gate
After verified preflight, prepare matched T4 training-only notebook using frozen conditions (three seeds × three depths × ten epochs). Record source, exact split, environment, training-only preprocessing, selected checkpoint hashes, clean train/validation, fixed epoch-10 metrics, paired differences and MACs. Separate E4_DEPTH output directory; no held-out test. Match Juraiz's width schemas, merge width and depth into a single Exercise 4 submission notebook. Do not change baseline or frozen protocol. Report 300 provisional words only after verified actual metrics. Full submission reproduction remains pending.

## Verified synthetic preflight result
Saved notebook `4cb9dbecb73e9f0bcf1127062a84e0e69fdfd841`, blob 58e86e54d6ccdd0900f5625d96e639ce98d95f1f. All five code cells unchanged and executed, 22 pinned files, 36 tests passed in 4.05 s, all three architecture counts and MACs, six synthetic runs and 12 epoch rows, three embedded plots, 33 artifact hashes checked by notebook. No official dataset access. Temporary files not independently retrieved. No formal metrics or report findings inferred. Formal training notebook preparation follows on a separate branch.

## Approved formal training handover
Open `notebooks/Exercise_4_Depth_Training.ipynb` on `feature-shamha-e4-depth-training` (prepared commit `7de49f74492b90c4bb4506b873434b5474e404af`). Select a fresh Tesla T4 GPU runtime, Run all, authorise Drive. Numerical packages must match torch 2.14.1+cu130, torchvision 0.29.1+cu130, numpy 2.4.6 and CUDA 13.0; other deviations recorded. Notebook uses the existing `dataset_cache/cifar-10-python.tar.gz`, reads only five training batches and class metadata, requires original split and statistics, prohibits test evaluation. No download or fallback to alternate settings. Nine independent runs (3 depths × 3 seeds × 10 epochs), all selected models restored, per-seed artifacts saved immediately. New folder: MyDrive/PUSL3123-ML-Coursework/training/E4_DEPTH/<run_id>/. Acceptance: 36 integrated tests, three GPU smoke checks, nine selected records, 90 epoch records, 30 aggregate rows, six paired records, ten paired-summary rows, nine checkpoint hashes, three PNG/SVG figures, run status and SHA-256 manifest. Final message TRAINING COMPLETE. Preserve failure folders. Do not rerun successful experiments or change approved settings. Save notebook to same branch and verify Drive evidence. New formal code paths are statically checked but not yet runtime-tested; no final results claimed. Coordinate combined E4 submission notebook with width owner.
