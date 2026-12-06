# Juraiz — E3 integration review and held-out release preparation

Date: 6 December 2026. Review scope: main `e5d5592946fdbeb5cb52a18051ae537234708a9b`, PR #36 head `a8a4e538376f29668eefc58db6c3d2880cb37eb2`. This is a technical review and decision-preparation record, **not a held-out release, E3 acceptance, member attestation or submission approval**.

## 1. Verified and outstanding

| Check | Status | Evidence |
|---|---|---|
| Original E1 archive | PASS | Local ZIP 55,798,562 bytes; SHA-256 `3722dbb3e713a54571939ddc36b8e6900a59bb60b5f19fc92fbf66f0f1b9c4a8`; ZIP CRC and 23/23 original file hashes match integrity anchor `2281c463b2f4a9a229ec6ed2be10a76331d758c3e3e792e38422b5ab19c018d0`. Retain unchanged. Shared packaging transfer not verified. |
| E3 original formal campaign | PASS — prior byte audit | 6/6 archive and 78/78 internal artefact hashes, six checkpoint hashes and 60 epoch rows; original 26 campaign/test-evidence files unchanged in subsequent review. No fresh training. |
| Combined E3 selection index | PASS — static identity audit | All six entries agree with the original receipt, archive, checkpoint and raw selection-manifest hashes, permit hash and source identity. Six distinct condition/seed selections. See canonical digest below. |
| Aggregate export integrity | FAIL | Three committed CSVs use LF, but the supplied manifest hashes match the CRLF representation exactly. See section 3. No original archive change is needed. |
| Portable E3 saved executions | PASS — saved outputs only | Previous review checked eight code cells, source parity except MODE, sequential counters and no errors in saved reproduce_results/preflight notebooks. No new runtime execution claimed. |
| E3 independent formal restoration | NOT CHECKED — incomplete evidence | Full-precision validation and clean-training metrics, strict checkpoint loading, environment and output hashes still require supplied restoration audit evidence and review. |
| E3 historical evaluation | FAIL — release procedure | Recovered evaluation notebook and original test ZIP establish recorded evaluation without verified group release. No retrospective approval; group decision pending. |
| E1/E2 official test evaluation | BLOCKED | Genuine separate prospective authorisation, verified E3 selection evidence and agreed disposition of deviation required. |
| Contribution statements | NOT CHECKED | Each individual must explicitly attest their actual work; proposed wording is not confirmation. |
| Final report / submission ZIP | NOT CHECKED | Integration, accepted metrics, clean extraction execution, dependency verification and final review pending. |

## 2. Canonical E3 selection identity

File at reviewed PR #36 head: `results/training/E3_REGULARISATION/aggregated_training/combined_selection_manifest.json`.

- Raw file SHA-256: `c292adaddd01bc9814f4b11fd007a7957203999a1d1f4b1cb8dff083055ddf30`.
- Canonical SHA-256 including the descriptive note: `5782da754e8d9fc667c56b2c0fde47c918e72dba0d40bb0730d75e5bd8ca25ce` — **not the portable notebook release digest**.
- Canonical SHA-256 excluding only the top-level descriptive `note`: `c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0`. This matches the notebook's constructed selection index (which has no note) and the shared JSON digest convention (sorted keys, separators comma and colon, UTF-8). Computed independently on the reviewed file. Recompute from the final reviewed snapshot before use. Do not remove or rewrite original archive manifests.
- Proposed shared logical selection ID for both E3 conditions: `E3-FORMAL-CAMPAIGN-15100b17`. This is a new index identity, not an original training run ID. Group must agree the identity and exact digest; neither is authorisation.

| Condition | Seed | Original run ID | Selected epoch |
|---|---:|---|---:|
| E3-DROPOUT | 42 | 9ee3ebf37bf7495eba348213149362a2 | 10 |
| E3-DROPOUT | 123 | 27ad35b0a5754140ad3a98d9b1d782b4 | 9 |
| E3-DROPOUT | 2026 | e3cc8e1973994d7580a679defc0d75b1 | 10 |
| E3-AUG | 42 | 210c02be58a948e99ddd7ecef157cc2e | 10 |
| E3-AUG | 123 | 1fa5473a49c041d4908af51e23dc7deb | 10 |
| E3-AUG | 2026 | 14c08428af0f4caaba940049d2ac345b | 9 |

All six source identities match `15100b17e610491a8c33b8bc1ede9293ef45a7fc`. Split: `6fd889f2901d0ca1d45469f1aab24ea01030a95213bbf77fcffde299f9573f2f`. Raw per-run selection file hashes in the index are not the per-run canonical JSON hashes; preserve the distinction. The combined digest is an index of the existing six runs, not a new training run or a claim of restoration.

## 3. New reproducibility finding — Amandi to correct in PR #36

The committed blobs were independently retrieved as base64 and decoded: all three aggregate CSVs have LF, matching the retrieved text. SHA-256 of LF bytes fails the committed manifest. Replacing LF with CRLF reproduces the expected hashes exactly. This is consistent with line-ending normalisation, not a numerical disagreement.

| File (aggregated_training) | Committed LF SHA-256 | Expected CRLF SHA-256 |
|---|---|---|
| selected_metrics.csv | 120456764fef72bf7ea248c6db60bb19a024edfb4d8666a64520feef89042411 | 820d2174dd4128e3e78332a7d92771a955958da7e954ffe4938e6f2bf73221d0 |
| epoch_metrics.csv | dbc57a0ac09d6d8f6977d6ecf729c40c32e982230aacf024fc350d5bf3782e5c | 64f71c9af6696e4328c9c8d65428806ab39c8c82b333947d0fdb90688b66daec |
| aggregate_metrics.csv | 51a88bc3655ce9ff01d418e878a6e3a9a20cd41eba2a9ae6d900ddea3b30a48a | 577b26e61818afc1114793dc3a5ef28bd6142be1074e0643b9fbecb84b705dea |

The README and combined index hashes passed. Restore the originally intended CRLF bytes, use a scoped `.gitattributes` rule for these immutable derived artefacts (e.g. `results/training/E3_REGULARISATION/aggregated_training/*.csv -text`), stage and verify the committed blobs against the original manifest. Alternatively create a separately versioned, explicitly documented regenerated LF export with its own manifest; do not silently replace the old manifest. Verify the comparison CSVs and the full regression suite as well. No retraining or test access is required for these fixes.

For release safety, the portable E3 evaluate mode presents existing evidence rather than performing new inference. It must use the same strict release validation as the baseline helper, reject placeholder/duplicate approvals and malformed selection entries, bind the acceptance decision to the exact release, selection and preserved ZIP digests, and exercise negative synthetic cases. Preserve the historical executed evaluator. Do not use it to repeat official evaluation.

## 4. Group decision worksheet — pending

Historical test export: `results/test/E3_REGULARISATION/E3_TEST_RESULTS_wv3tzaex.zip`, SHA-256 `34ab66ead82541b996ba6c04778feaf3c29b504a69d2efa8e3ed648ba4249683`. Metadata explicitly records `group_approval_verified: false`. The recovered notebook records checkpoint/dataset hash checks and reproduction of validation accuracy before opening the test partition. This supports the evaluation's technical provenance but does not establish every aspect of the actual chronology or absence of post-test decision changes.

Prerequisites: Amandi explicitly confirms the exact chronology and whether any experimental choices changed after seeing the test outputs; supply full-precision restoration audit; fix derived byte integrity; review final code and saved executions; reconcile any evidence discrepancies. Preserve originals and consult the module leader if acceptance of the deviation is uncertain. Never backdate approval or label historical evaluation as authorised.

Record two distinct actual decisions, each with date/time, decision reference, verified evidence and each member's explicit approval:
1. Whether to accept the preserved E3 historical results, reject them, or seek module-leader guidance, including the deviation and limitations.
2. Prospective authorisation for E1 and E2 only, once frozen selections and group agreement are verified. No E4 test evaluation and no repeated E3 test evaluation.

Decision participants: Juraiz — pending; Shamha — pending; Amandi — pending. No approval is inferred from roles or this document.

### Inert candidate release mapping — do not use for evaluation

The following is a planning example only. Its status and approval fields deliberately prevent use. After all gates pass and real approval is recorded, construct the actual release file from the verified final evidence; do not change status solely to bypass a guard.

```json
{
  "status": "NOT_RELEASED",
  "approved_by": [],
  "decision_reference": "",
  "condition_config_reference": "",
  "all_condition_choices_frozen": false,
  "regularisation_selections": {
    "E3-DROPOUT": {
      "run_id": "E3-FORMAL-CAMPAIGN-15100b17",
      "selection_sha256": "c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0"
    },
    "E3-AUG": {
      "run_id": "E3-FORMAL-CAMPAIGN-15100b17",
      "selection_sha256": "c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0"
    }
  },
  "approved_runs": {
    "20261203T191855404613Z": "7f46804645b74de5970e4fb4254e6c705dbbafc09417f0dfd5fac31aa6cb9f82",
    "20261203T192959262391Z": "639f4d398bc859c8609351d238e6338473a03b6d60ff8e38bb3ee3fa149e8af6",
    "E3-FORMAL-CAMPAIGN-15100b17": "c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0"
  }
}
```

The actual separate E3 acceptance record must bind the final release file's raw SHA-256, canonical combined selection digest, original test ZIP digest, genuine decision reference and exact approving membership. Do not supply an ACCEPTED status until the group has actually agreed. Verify both actual release records against the final code and decisions, not just their structure.

## 5. Juraiz's individual closure

- Original E1 bundle independently rechecked; transfer to the team's shared packaging location still requires confirmation.
- Prior E1/E4 development and review evidence remains unchanged.
- E1 official evaluation: after genuine release only, use updated `notebooks/Exercise_1_MLP_Submission.ipynb` in evaluate mode with the verified original run directory, actual release, exact dataset archive and matched T4 environment. No archival evaluate-only route, retraining or repeated evaluation. Record actual metrics, per-seed/aggregate losses and accuracies, gaps, output hashes and provenance. Finish E1 report and register after review.
- Contribution wording for Juraiz's confirmation: “Juraiz established the shared dataset, preprocessing and training framework and coordinated the experimental protocol. He developed and evaluated the MLP baseline in Exercise 1 (development validation only) and conducted the network-width investigation in Exercise 4. His contributions included formal development training, checkpoint restoration, reproducibility testing, experimental analysis, preparation of the corresponding report sections and review of the combined Exercise 4 notebook.” This remains proposed; no member attestation recorded.
- Shamha coordinates dependencies and clean ZIP preparation, evaluates E2 only after release, supplies actual baseline results, and reviews final packaging. Amandi owns E3 corrections and report integration.

## 6. Tracking and handover

Proposed reconciliation for shared records when PR #36 and this review are integrated: ML-002 access complete (Amandi pushed PR #36); ML-007C In progress (six formal runs verified at byte/selection level; final restoration, integrity repair and deviation decision pending); ML-008 In progress (validation-based E3 comparisons prepared; test comparison and final report pending); ML-009 In progress, held-out gate BLOCKED. ML-006A remains Reviewed, ML-006B Tested, E4 development Reviewed. Add the verified review reference to PROJECT_STATUS.md and REPORT_STATUS.md and record actual member-confirmed contributions only. Do not overwrite Amandi's concurrent tracker edits or change existing formal run rows. No personal contribution attestation, release record, test result or final submission approval is created by this review.

Next owner/action: Amandi fixes aggregate export integrity and supplies outstanding restoration and chronology evidence; Juraiz rechecks the final index and coordinates the two genuine decisions; Shamha verifies integration/dependencies. All members approve final report and ZIP after valid evaluations and audit.
