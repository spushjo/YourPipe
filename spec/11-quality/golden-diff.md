# Golden diff results

Script: `spec/_proof/golden_proof.py` (general logic: header-detect → normalise → calc → resolve; no hard-coded values).

| Sheet | Rows | Result |
|-------|------|--------|
| 10.25 | 6 | PASS (sums + chain match) |
| 12.25 | 30 | PASS |
| 10.25 2 | 24 | PASS |
| 09.22 | 10 | PASS (reset sheet) |
| 06.26 | 28 | PASS (reset sheet) |
| 06.21 | 22 | PASS (Layout A mapping) |
| 06.22 | 10 | ANOMALY (documented) |

Anomalies (spec defects fixed, not script hacks):
1. Legacy AVERAGE over 34 rows (blanks=0) vs platform avg over written rows — platform semantics adopted (06b §4); divergence is the D3 fix working as intended.
2. 06.22 raw zone shifted (X holds Q under "Наработка"; `E15='=W15'`) — handled by REQ-IMP-009 + VR-012; sheet is mislabeled, general logic correctly refuses to reproduce it.

Synthetic fixtures F-1..F-3: `tests/fixtures/templates/` (vertical table, transposed, merged/hidden/image/CF). Proven pairs kept as reference examples in `tests/fixtures/`.
