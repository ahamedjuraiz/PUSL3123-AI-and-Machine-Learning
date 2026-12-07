# Final extracted submission audit — Shamha (7 December 2026)

## Scope and preparation status

Reviewed notebook source revision `8a3c9b298405d6414fcc9acf6fe1710b26aa74a4` (PR #54). Raw SHA-256 and ordered cell-type/source SHA-256 independently pinned from the actual four GitHub notebook files. The runner checks those anchors against the packaged files, the candidate's separately provided ZIP digest, all package manifest entries, notebook cell IDs and compile checks, the accepted E3 record and both original checkpoint member inventories. The runner is a separate audit utility; the builder's four-notebook submission inventory does not need an additional notebook or this verification evidence.

Shamha's original E2 bundle was downloaded again and checked: 2,376,641 bytes, SHA-256 `d495c89af1c5387984abbed3820d2e37d2771aab272bdaefe1febbb7e5854ce5`, CRC PASS, 26 files, 25/25 original member digests match. E2 member manifest SHA-256 `0777630995d2d9779efcb5b22e32b79da6651dd58aef9453ac52c2c6acf95293`. Juraiz's download is confirmed by the team and latest project status. The E1 original archive is still not accessible through Shamha's connected Drive account (404); Juraiz can assemble using his verified E1 archive. No assembled candidate was located through the accessible Drive search. Do not assemble competing packages or replace original checkpoints.

## Execute the audit once the candidate is available

Use the **same** candidate ZIP and its separately reported SHA-256 from the builder. Do not recompute a new expected hash from a possibly modified file and call that independent verification. Use Python 3.13 with pip available on the host and a CPU runtime; the default runner creates a new virtual environment and installs the pinned dependencies. The `--existing-env` diagnostic is not a clean-install pass. On a local shell:

```bash
python scripts/audit_final_submission.py PUSL3123_Submission_Audit_Candidate.zip \
  --expected-sha256 <builder-reported-zip-sha256> \
  --output ../PUSL3123_final_execution_audit
```

By default the source reference must be `8a3c9b298405d6414fcc9acf6fe1710b26aa74a4`. If the builder was executed from a later reviewed commit with **identical pinned notebook contents and requirements**, supply its exact source reference using `--source-ref`. If any pinned notebook content differs, review the actual changes and refresh the trusted notebook anchors before execution; never bypass the checks. Output directory must not exist. The runner retains installation and execution logs, shared pytest result, resolved dependencies, isolated kernel smoke evidence and each executed notebook. It runs all eight cases independently (7 + 15 + 31 + 6 code cells per mode, expected 118 total), with no original-data training or test inference. E3 is executed from the extracted package root with only `MODE` and `OUTPUT_PARENT` changes; the others use fresh case directories and only the intended mode. Source/manifest integrity is rechecked after execution. Default replay compares per-seed metrics to package evidence; synthetic preflight is separately identified. Failure evidence is retained. Read `audit_status.json` and `execution_results.json` in `PUSL3123_Final_Execution_Evidence.zip`; verify the outer archive digest and all manifest bytes. A pass is an execution gate only, not final submission approval. Do not include the evidence ZIP as a coursework notebook.

## Verification completed for the runner itself

Python compilation PASS. Eight local checks PASS, using Python 3.13.5 and the already compatible CPU environment: safe extraction/wrong checksum/tamper rejection; traversal rejection; E3-style nested manifests; safe mode and source-array normalisation; numerical parity and duplicate-row rejection; six retained V4 run statuses and all 139 real internal output hashes; original E2 archive and all 25 member digests; standard IPython kernel launch with deliberately poisoned inherited Colab profile. See `docs/FINAL_AUDIT_RUNNER_VERIFICATION.log`. Repeat with:

```bash
python -B scripts/verify_audit_runner.py /path/to/PUSL3123_Audit_V4_Recovery.zip /path/to/E2_Original_Checkpoints_and_Evidence.zip
```

Local fixture and prior-evidence checks are **not** the actual fresh-install, full shared pytest, extracted eight-case or final PDF checks. Those remain NOT CHECKED until the exact candidate is accessible. Source-only presentation edits after earlier tests mean the final candidate must still be executed, not assumed verified.

## Handover and tracking

Juraiz: build once with both verified bundles and the actual accepted E3 record, share the resulting candidate ZIP and its independently recorded SHA-256/source revision with Shamha (or upload the exact ZIP for the audit). Shamha: run the audit, independently verify evidence, compare report figures/metrics, and record blockers or PASS for each gate. Amandi: complete the report and remove editorial placeholders. All: confirm actual contributions, review the final PDF and approve only the exact audited deliverables. No new training, official inference, decision or grade claim.

Proposed tracker updates to ML-009 and CONTRIBUTIONS.md: E2 access and original E2 archive verification PASS; final audit runner implemented, eight local helper checks passed; exact extracted candidate and fresh environment execution pending. Preserve concurrent tracker edits; record actual contributions after review.
