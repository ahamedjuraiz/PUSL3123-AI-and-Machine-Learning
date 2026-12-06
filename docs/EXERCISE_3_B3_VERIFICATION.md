# Exercise 3 — B3A deterministic execution and provenance verification

## Scope
Colab CPU execution completed 2026-12-05 20:40:25 UTC (6 December in Sri Lanka). Base commit `37896823ff2432ecc9879fa0629e4c94ffc952d7` and three-file B3 overlay. Python 3.13.18, torch 2.14.1+cpu, torchvision 0.29.1+cpu, one PyTorch CPU thread. This is a development candidate, not an authorised formal source.

## Verified results
- 63 regression tests passed in 9.60 seconds, including eight provenance fixture tests.
- Two conditions, seeds 42/123/2026, two repeats each, two epochs per fit: 12 fits and 24 epoch rows. Each fit selected epoch 1.
- All seven recorded comparison criteria passed for every pair, including exact model and optimiser tensor equality. Independent review confirmed matching history and selected metric JSON excluding duration and identical checkpoint bytes for all six pairs.
- All 42 evidence hashes, 35 source hashes and three overlay hashes match original bytes. Notebook's four non-empty executable cells match the prepared version; saved execution counters 1–4, no recorded errors. Evidence ZIP SHA-256: `0fd60205db000a54b7ada047f9534893fc33891ea0260f9580d8cd90c0edc38d`.
- Evidence: `validation/Exercise_3_B3_Determinism_Check.ipynb` and `validation/evidence/E3_B3/`. All official test metrics remain null; no formal training or official test access recorded.

## Limitations and next gates
Review of saved execution and file bytes is not a new training rerun. CPU repeatability does not establish cross-platform or GPU determinism. Temporary Git fixture tests do not prove real repository provenance or authentic approval. B3A committed evidence verification, B3B actual clean Git export and independent manifest pinning, integration into the formal runner, persistent storage, B4 real training-only data and GPU checks, and B5 readiness remain outstanding. Formal training and held-out evaluation remain locked. Synthetic metrics must not enter the formal register.
