# Final source-code submission release — 7 December 2026

Group review and approval were reported by Juraiz on 7 December 2026, with an explicit request to finalise the submission. This records the group's confirmation as reported by Juraiz; no separate member reattestation is claimed.

| Item | Value |
| --- | --- |
| Final submission archive | `PUSL3123_Source_Code.zip` |
| Size | 63,372,214 bytes |
| SHA-256 | `6fc4b0cbb42c2cfcf93294fb3b009d2bc68e89644020ddbcfa7c1f9e1dda9e82` |
| Original clean-audited candidate SHA-256 | `a9b22b186169328dbbde4a713a48aaea8380a78b95657e2ab59eafa1ada7147c` |
| Original audited source commit | `bc260b06f2d1df6dd2987a416aba49c629f8ae21` |
| Original clean audit | PASS_CLEAN_EXTRACTED_EXECUTION |
| Final archive CRC / inventory / manifest | PASS; 191/191 manifest entries |
| Unchanged original payloads | 189/189 |
| Submission notebooks | Four, 59 code cells |
| Group approval | Confirmed as reported by Juraiz |

The original audit candidate is preserved. The final ZIP changes only the outer folder name and `README.md`, `package_status.json` and `sha256_manifest.json`. Every other entry was independently compared byte-for-byte to the original audited archive, and the regenerated manifest and CRC were checked. All notebook, source, test, configuration, dependency and historical experimental bytes are unchanged. The clean execution audit is inherited from the exact original audited payloads, not a claim of another fresh installation or full runtime execution after the administrative change.

The [original audit record](SHAMHA_FINAL_CLEAN_EXECUTION_PASS_2026-12-07.md) records 69/69 tests, 8/8 notebook cases, 118 cells, 333 output hashes and 378 numerical comparisons. Optional full GPU reproduction was not repeated. Historical held-out safeguards and E3 acceptance records are not changed by this submission approval.

For submission use the final source-code ZIP and the separately approved report PDF, not the internal audit evidence ZIP. Do not rebuild the final archive from a moving main branch merely to reflect subsequent documentation edits. The historical builder and its candidate README remain intact so they continue to describe its pre-approval output accurately.
