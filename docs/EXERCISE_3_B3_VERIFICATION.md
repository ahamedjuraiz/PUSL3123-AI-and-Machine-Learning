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

## B3A committed audit and normalisation exception
B3A commit `8a8d47c898d0fef61dc1768882f3360a59c2cca1` contains 51 changed files. Prior audit recorded 78/78 cumulative evidence and 35/35 executable source checksums. The three overlay hashes matched the original development candidate; only two match the historical committed archive exactly. The local `.gitattributes` SHA-256 matched the original overlay (`f92e5ea8aedb1a0c467e13f97d0728f7e74020ae7b754c843b455e6effd02c43`); the original archive hash for that file was `d8e40e5250c78db8688de38c8ebd8c58e889b6fde93b652e1620edea6addd097`. Git reported LF index and mixed working line endings; filtered working blob and HEAD blob both `4a35c185409beac23e648f8ebf7ab4eff7b29260`. This is a documented normalisation exception, not a raw-byte match. Member confirmed B3A contribution.

## B3B actual committed-source provenance
First local export failed with `Archive differs from committed blobs`; retry using the same filenames was rejected with `Output already exists`. Original failed archive retained outside repository. Windows Git reported `core.autocrlf=true`; process-only override `core.autocrlf=false`, `core.eol=lf` and new output filenames enabled successful export. Comparing old and corrected archives showed 113 exact matches and 135 CRLF-to-LF differences across 248 files, with no unexplained differences. Corrected tree is `5bdce89eabdcaeabe21719e3f4bcde5e746960aa`; earlier reconstructed tree `7d6d6f268a93afd8a8a4785a21086972415a0641` was from the converted archive and is superseded.

- Source commit: `8a8d47c898d0fef61dc1768882f3360a59c2cca1`.
- Corrected archive SHA-256: `674489bed2789cbe3458bd0ce4b9926d93cdd3e8b9c475ed20d5ad4bf3dd0893`.
- Manifest SHA-256: `745a517b896839b5a107b624a45520bc0c8581b4c100c246ba2b9ad4b730a6c3`.
- Colab completion: 2026-12-06 01:56:29 UTC; Python 3.13.18, Git 2.43.0. Four non-empty executable cells match prepared notebook, no recorded errors. Saved outputs show 248/248 extracted files, reconstructed tree match, six negative checks (wrong digest, wrong commit, modified manifest, modified source, missing source, unexpected source), and final source integrity pass.
- Independent review recomputed 248/248 archive file hashes, archive digest and 4/4 evidence checksums; original manifest bytes match exactly. Evidence ZIP SHA-256: `cec416c3352edb9a6dd9ead10d3c1854ba9e50b8754dd175a492700ce5cb486c`. Evidence: `validation/Exercise_3_B3B_Provenance_Check.ipynb`, `validation/evidence/E3_B3B/`.

This review verifies saved execution and bytes, not a fresh Colab rerun or direct access to GitHub. The provenance binds the historical B3A revision only; subsequent executable changes require fresh review and pinning. Group approval, formal runner integration, GPU/data preparation and readiness remain separate gates. No formal training or official test access recorded. B3B committed evidence verification pending.

## B3B committed closure
Commit `cab9fb1eab26588ae7c710a3391873a9132d1344` contains ten intended changes. All 82 cumulative E3 evidence checksums match in the committed archive (rechecked during B4.1). Member confirmed B3B contribution. The historical B3A provenance does not authenticate subsequent revisions; formal runner integration and fresh final-source verification remain required.
