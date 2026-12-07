# E3 existing held-out evidence acceptance — 7 December 2026

Juraiz reports unanimous agreement by Juraiz, Shamha and Amandi to accept the preserved E3 test results for final reporting, acknowledging the procedural deviation and without repeating evaluation. Juraiz separately reports Amandi explicitly confirmed no experimental configurations, checkpoint selections or model decisions changed after viewing the original test results. [Group decision](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/36#issuecomment-7471691903); [attestation record](https://github.com/ahamedjuraiz/PUSL3123-ML-Coursework/pull/36#issuecomment-7471756400). Individual replies/signatures were not independently obtained. These reported confirmations satisfy the team's separate acceptance prerequisites in the 6 December decision; they are not module-leader approval or retrospective authorisation.

The original six selected checkpoints preceded test inference; the original evaluation metadata records group_approval_verified=false. Preserve this fact and disclose it in the report. The independent saved restoration export audit (PR #48) passed 24/24 full-precision metric matches and 126 field checks. The original test export was decoded again from GitHub, SHA-256 and CRC verified; six per-seed checkpoint hashes, epochs, development metrics, test accuracies, test losses and paired gaps matched the combined selection and final comparison. No new data access, training or inference. All six E3 rows updated with original full-precision test accuracy/gap and loss in notes; all 24 other rows preserved.

Machine-readable acceptance: `configs/e3_existing_test_acceptance_2026-12-07.json`.
- Corrected release raw SHA-256: `4bf717d4e57638f4a1e17ecc27538aee0766e1fcd7028ba7d013a33b31054851`.
- Combined selection canonical SHA-256: `c3326355960e891302f5b612be414f5f6077d21ec7ec6e8b28d4a4fabdb62be0`.
- Original test ZIP SHA-256: `34ab66ead82541b996ba6c04778feaf3c29b504a69d2efa8e3ed648ba4249683`.
- Original metadata and archives remain unchanged; no new evaluation authorised.

| Condition | Test accuracy (%; mean ± sample SD) | Clean train–test gap (pp) | Test loss |
|---|---:|---:|---:|
| Baseline CNN | 71.33 ± 0.48 | 12.05 ± 2.45 | 0.8821 ± 0.0096 |
| Dropout | 72.98 ± 0.19 | 6.19 ± 0.19 | 0.7893 ± 0.0070 |
| Augmentation | 72.38 ± 0.51 | 1.63 ± 0.59 | 0.8015 ± 0.0156 |

Next: Amandi consolidates the E3 notebook, binds the acceptance and corrected release hashes, reconciles frozen historical protocol identity, reproduces the comparison from package-local evidence and completes report review. Shamha verifies the final extracted ZIP. Final PDF/ZIP and group submission approval remain pending.
