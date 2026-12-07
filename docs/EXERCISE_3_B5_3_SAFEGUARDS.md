# Exercise 3 — B5.3 essential training safeguards

Starting commit `ac23bf21ac2f12491e89cf389c646ef48b4008d6`. Candidate only: `FORMAL_RELEASED=False` in `src/e3_schedule.py`. A reviewed B5.4 source release is required to enable training; source provenance alone never authorises training. No official evaluation mode is exposed. The provenance identity field `formal_training_authorised=False` describes provenance-only verification, not a training approval. The frozen settings and baseline evidence remain byte-identical.

## Implementation
- `src/e3_schedule.py` is a Python standard-library Windows coordinator. Use the single canonical formal ledger `%USERPROFILE%\E3_persistent\formal_campaign` outside Git. The deterministic proposed order is dropout seeds 42, 123, 2026, then augmentation seeds 42, 123, 2026. Order is logistical, not a hyperparameter. One reservation per key; an exclusive directory lock prevents concurrent ledger changes. The next reservation requires the predecessor acknowledgement chain and re-verification of all previous saved ZIPs/receipts. Acknowledgement copies exact verified bytes to the ledger, flushes them and records the receipt and archive digests. Source commit and manifest digest remain fixed within a campaign.
- `src/e3_experiment.py` accepts one condition/seed and a Windows permit plus independently supplied permit digest. The output directory must use the reserved run ID; the permit digest binds configuration, checkpoint metadata, selection and summary. Formal mode requires the release lock to be lifted, a matching T4/CUDA/core package environment, deterministic CUDA workspace set before process start, clean `pip check`, verified official archive and 45,000/5,000/45,000 training/validation/clean-training views. Ten epochs, Adam 0.001, batch 128 and frozen preprocessing/selection remain unchanged.
- `src/e3_durable.py` validates mode-specific epoch counts, sample counts, selected losses, checkpoint metadata, frozen normalisation for formal mode and permit bindings. Synthetic mode remains backward-compatible. Formal export/recovery accepts `mode='train', permit_sha256=<trusted digest>`; neither export nor recovery is training or held-out authorisation.

## Candidate verification (synthetic only)
Use a fresh CPU Colab runtime, after candidate commit and independent source/manifest audit. On Windows, issue one synthetic permit using the separate ledger:

```cmd
python src/e3_schedule.py --ledger "%USERPROFILE%\E3_persistent\B5_3_preflight" issue preflight <full-commit> <manifest-sha256> E3-DROPOUT 42
```

Open `validation/Exercise_3_B5_3_Safeguards_Check.ipynb`, supply reviewed source anchors and upload the source/manifest, then run the regression and permit-bound synthetic export. Supply the printed Windows permit SHA-256 and upload ledger folder `0/permit.json`. Download the run ZIP and receipt, compare CertUtil values to the Colab values. Use the independently recorded receipt digest:

```cmd
python src/e3_schedule.py --ledger "%USERPROFILE%\E3_persistent\B5_3_preflight" ack E3-DROPOUT 42 "%USERPROFILE%\Downloads\Amandi_E3_B5_3_Run.zip" "%USERPROFILE%\Downloads\Amandi_E3_B5_3_Receipt.json" <receipt-sha256>
```

Only after acknowledgement should issuance for `E3-DROPOUT 123` succeed; duplicate 42 issuance and issuance of 123 before acknowledgement must fail. Preserve permit/ack files, downloaded receipt/ZIP, screenshots and executed notebook. Do not run the second synthetic experiment; the local integration test already exercised all six keys.

## Dependency/readiness decision
B4.1/B4.4 records indicate the matched GPU/core package versions but `pip check` reported IPython missing Jedi. Do not modify frozen requirements or change torch versions. In the actual B5.4 GPU runtime install only the missing compatible Jedi dependency if needed, rerun `python -m pip check`, record package inventory and deterministic settings, and require a successful check before formal execution. Other conflicts must be reviewed, not ignored. No GPU dependency installation performed here. The existing submission notebook remains locked; B5.4 must supply a reviewed formal entry point and later aggregation of six isolated selections. The held-out plan requires separate group approval and review of the six selected checkpoints; do not use synthetic results or invent a combined selection manifest.

## Scope and limitations
The ledger prevents duplicate reservations and premature next permits within the authoritative Windows campaign. It is not a distributed lock, digital signature or protection against a user copying a valid permit into another fresh runtime, creating an alternate ledger programmatically, modifying the ledger or bypassing the reviewed runner. Use one ledger, one runtime per reservation, never replay a permit. Stop on any stale lock, incomplete reservation, partial copy or corruption; preserve all bytes and seek reviewed recovery, never delete the ledger or retry training blindly. Local tests use temporary directories, real synthetic optimisation and a separate explicitly mocked formal-path fixture (no actual formal data/training). No automatic backup or exact optimiser/RNG-state interrupted-training resumption is established. Manual exports protect only successfully acknowledged data. Actual Windows/Colab execution, GPU readiness and formal release remain pending.

## Operational verification — 2026-12-06 UTC
Candidate `96b1954` recorded 69 passing Colab tests (42.87 s) and successful synthetic seed 42 export/recovery. Windows screenshots show duplicate and premature reservation rejection, matching ZIP/receipt digests, acknowledgement and subsequent seed 123 reservation. Independent byte review matched the acknowledgement and next permit hashes, predecessor binding, original permit identity and 13/13 run file hashes. Original permit bytes reconstructed from previously supplied fields and accepted only after exact SHA-256 match. Both non-empty notebook cells match the candidate; Colab added one empty cell. Compact evidence retains permit, acknowledgement, subsequent permit, receipt and summary; run ZIP remains outside Git. No second synthetic execution or formal training performed. Final committed audit and B5.4 readiness pending.

B5.3 final commit `e588db2`; member contribution confirmed. B5.4 readiness remains separate.
