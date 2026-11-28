# Traceability (JTBD/defect → requirement → section → acceptance example)

| Source | Requirement | Section | Example |
|--------|-------------|---------|---------|
| D1 | VR-002, REQ-DOM-001 | 07, 02 | 10.23 2 day/month swap |
| D2 | VR-003 | 07 | B10 hand-link ≠ last daily |
| D3 | VR-004, REQ-FIL-005 | 07, 06b | Q49 truncated → platform Σ |
| D4 | VR-005, REQ-IMP-002 | 07, 08 | "24.09.2025 0:00:00" → 2025-09-24 |
| D5 | VR-006 | 07 | 12.25 rows 43–44 = 41–42 |
| D6 | VR-007 | 07 | AL18 stray block |
| D7 | VR-008 | 07 | '1023 ', '1124' |
| D8 | VR-001, VR-009, REQ-DOM-002/003 | 07, 02 | resets 09.22/06.26; missing 08.22 |
| D9 | VR-010 | 07 | 04.22 stale K1 |
| D10 | VR-011 | 07 | K=Z in 10.25 |
| D11 | VR-013 | 07 | 503 numeric reasons |
| D12 | VR-014 | 07 | Q=AH empty |
| D13 | VR-015 | 07 | mm-dd-yy |
| D14 | VR-016, ADR-002 | 07, 10-adr | duplicated formulas → bindings |
| JTBD-1 (import) | REQ-IMP-001..004 | 08 | text dates, comma decimals |
| JTBD-2 (validate) | REQ-VAL-001 | 07 | BLOCK disables Generate |
| JTBD-3 (generate) | REQ-FIL-001..007 | 06b | 28/31/40-row worked examples |
| JTBD-4 (bind) | REQ-TPL-001..009 | 06 | overlap, suggestions, migration |
| JTBD-5 (chain) | REQ-DOM-001..009 | 02 | splits, resets, overrides |
| JTBD-6 (backfill) | REQ-IMP-005..009 | 08 | layout detect, reset/split proposals |
| JTBD-7 (archive) | REQ-API-002 | 05 | snapshot hash on Generated |
| JTBD-8 (admin) | API table | 05 | tokens, backup/restore |
