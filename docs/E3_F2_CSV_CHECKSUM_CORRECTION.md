# F2 — Aggregated CSV checksum correction

Source: uploaded feature branch ZIP (2), SHA-256 `8830af881620799b92a1d930cb9593af499f1e7789dfe50f9df834dafdc461d3`.

Three derived CSV files use LF in the branch snapshot. Converting LF to CRLF in memory reproduces the previous manifest digests exactly. No CSV data or original formal run archives were changed. Canonical LF chosen for the derived aggregate package; Git attributes enforce LF on checkout.

| File | Previous CRLF SHA-256 | Canonical LF SHA-256 |
|---|---|---|
| aggregate_metrics.csv | `577b26e61818afc1114793dc3a5ef28bd6142be1074e0643b9fbecb84b705dea` | `51a88bc3655ce9ff01d418e878a6e3a9a20cd41eba2a9ae6d900ddea3b30a48a` |
| epoch_metrics.csv | `64f71c9af6696e4328c9c8d65428806ab39c8c82b333947d0fdb90688b66daec` | `dbc57a0ac09d6d8f6977d6ecf729c40c32e982230aacf024fc350d5bf3782e5c` |
| selected_metrics.csv | `820d2174dd4128e3e78332a7d92771a955958da7e954ffe4938e6f2bf73221d0` | `120456764fef72bf7ea248c6db60bb19a024edfb4d8666a64520feef89042411` |

All five entries in the corrected manifest match the branch snapshot payload bytes. Local patch generated; live branch application and checkout verification pending. F1 restoration metric audit, test acceptance and baseline results remain outstanding. No training or test inference performed.
