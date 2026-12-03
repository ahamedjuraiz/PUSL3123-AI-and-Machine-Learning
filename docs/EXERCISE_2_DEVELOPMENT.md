# ML-006B — Exercise 2 development verification
Date: 2026-12-03. Owner: Shamha.
Scope: provisional baseline architecture and synthetic technical validation only.

## Implementation
Two 3x3 convolutions (32 and 64 channels), ReLU and 2x2 max pooling after each convolution, flattening and a 10-output linear classifier. Trainable parameter counts: 896 + 18,496 + 40,970 = 60,362. No dropout, augmentation, batch normalisation or output softmax. Architecture is proposed until group protocol agreement.

## Verified execution
- Base framework: main snapshot `e2e24e0bcd8c8d9847505c4bf4e6bfb603287621`; local copies of all five framework Python files matched their Git blob hashes.
- Model blob: `11df0bde04816923eb9c76684fbe1e0fd7d63509`. CNN test blob: `a647cd0d478f2c75901027b21a904d603963b99c`.
- Notebook blob: `8453e665a16f0dde841c6481e4da242f7a6ad06e`. E2 configuration blob: `0b4103871c05dd54db899cad1242b67ac0afec84`. Shared baseline configuration and CSV header also matched their Git blobs.
- Local command: `OMP_NUM_THREADS=2 MKL_NUM_THREADS=2 python -m pytest -q tests/test_cnn.py` — 3 passed in 3.26 seconds. Checks: exact layer types and parameter counts, feature/logit shapes, finite gradients, width configuration, parameter update, selected checkpoint restoration and metrics.
- Notebook schema validation and compilation passed. All code cells executed in order in synthetic mode with 12 training and 6 validation tensors for two epochs. Nine expected artifacts were verified: checkpoint, history, config, environment, split, metrics JSON, result CSV and two PNG plots. Test accuracy and generalisation gap were absent; no official data accessed.
- Run-control probes blocked development/final modes with the framework flag false, and blocked final mode under a draft protocol even with authorisation flags true.
- Environment: Python 3.13.5, torch 2.10.0+cpu, torchvision 0.25.0+cpu, numpy 2.3.5, PyYAML 6.0.3, matplotlib 3.10.8, pytest 9.0.2, nbformat 5.10.4. This differs from the shared pinned environment. Local notebook execution used a draft-status stub for the protocol text; the notebook's source, model, framework, baseline/E2 configurations and CSV header matched repository hashes. The real repository's protocol remains draft.

## Reproduction and next actions
From the checkout root, install the shared dependencies and `requirements-exercise2.txt` in an agreed compatible environment. Run `python -m pytest -q tests/test_cnn.py`, then execute `notebooks/Exercise_2_CNN.ipynb` in synthetic mode. Real runs require the validated framework fix, agreed settings, the shared persisted split file and its verified ID. Final mode additionally requires the frozen protocol and explicit group approval. Archive run outputs outside Git and record verified formal results only. Re-run integration checks after merging the shared non-finite-loss fix; validate in Colab and verify the pinned dependencies. E1 comparisons and coursework findings remain pending. No synthetic accuracy is coursework evidence.

No formal experiment or final test evaluation was executed. Personal contribution entries require each member's confirmation.
