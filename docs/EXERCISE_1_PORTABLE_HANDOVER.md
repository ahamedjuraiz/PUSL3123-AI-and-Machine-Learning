# Exercise 1 portable submission candidate

Owner: Juraiz. Historical executed notebook `notebooks/Exercise_1_MLP_Final.ipynb` and original evaluation-only verification are preserved. New candidate: `notebooks/Exercise_1_MLP_Submission.ipynb`. No actual held-out release or test results included.

## Reproduce and verify

1. Use a fresh CPU kernel for default `reproduce_results`; run all cells with no Drive account, archive or checkpoint folder. Expected 19 pinned source files, five original evidence files, three selected rows, 30 epoch records, seven original aggregate metrics plus a derived clean train–validation gap, two plots and a checksum manifest. No CIFAR-10 access.
2. Restart kernel, set `MODE = "preflight"`, run all cells. Expected 23 integrated tests, three-layer architecture/gradient/optimiser check, two independent tiny fits, four epoch rows, two restored checkpoints, two figures and manifest. Keep synthetic results out of report.
3. Optional `train`: set `ARCHIVE_PATH` to verified official archive and `CONFIRM_TRAIN = True`. Use recorded T4 numerical environment or documented approved deviation. Three seeds, ten epochs, training-only extraction, no test access. Original formal results remain the report evidence. This mode is a reproducibility option, not a request to retrain.
4. After actual separate group release only, `evaluate`: set local `ORIGINAL_RUN_DIR` to intact original 23-file run folder named `20261203T191855404613Z`, `ARCHIVE_PATH` to official archive, and `RELEASE_PATH` to actual release JSON. Use matched T4. All 23 original SHA-256s, selection manifest and both baseline selection digests checked. Output uses a stable separate path to prevent repeat evaluation. The existing verified evaluation-only notebook remains the owner's original run workflow; **do not execute both workflows for the same official evaluation**. Portable workflow is an alternative, not a second test run.

## Dependencies and packaging
Python 3.13.16 and torch 2.14.1+cu130 / torchvision 0.29.1+cu130 / numpy 2.4.6 were recorded for original formal training. See `requirements-colab-observed.txt` and `docs/REPRODUCTION_ENVIRONMENT.md`; use compatible PyTorch/torchvision wheels for CPU or CUDA and install numpy, PyYAML, pytest, matplotlib, Jupyter. Confirm resolved versions in final clean ZIP. Default results mode requires Python and matplotlib only. No external files required for default or synthetic modes beyond compatible installed packages. No private account access. The final submission must contain the original required test evidence and a portable, verified local checkpoint bundle or explicitly documented reproducible alternative; do not include the private dataset archive or credentials. The actual final package and final evaluation-results import are not yet complete.

## Acceptance
Static source/read-back verification before execution. Saved default and fresh CPU preflight outputs and checksum evidence required before marking this candidate Tested; original-checkpoint evaluation, formal training reproduction and final clean extracted ZIP are separate gates. Preserve all original experiment artefacts.
