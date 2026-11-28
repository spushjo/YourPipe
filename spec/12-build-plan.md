# 12 — Build plan

Purpose: vertical slices with acceptance tests + implementer briefs. Audience: implementers. Status: drafted. Dependencies: `05-technical-architecture`, `13-development-method`.
Inputs to read: `05-technical-architecture.md`, `13-development-method.md`.

## Slices

- S0: test harness + fixtures + xlsx round-trip suite.
- S1: fill engine driven by hand-written bindings reproduces 10.25 (no UI).
- S2: import + normalisation + validation.
- S3: period chain, events, report lifecycle, download.
- S4: template import + lint + grid viewer + minimal binding (field/table/aggregate) + test fill.
- S5: auto-suggestions, placeholders, versioning, re-import migration.
- S6: history backfill, admin hardening.

## Test lists (examples)

T-S1-004 | fill_table_underflow_keeps_unbound_cells | fixture: layoutB-10.25 + 28 daily rows | expect: rows 43–48 untouched, row 49 sums match | REQ-FIL-001 (example in 06b)

T-S1-005 | fill_40_rows_insert_shifts_totals | fixture: layoutB-10.25 + 40 rows, overflow=INSERT | expect: totals at row 55, Σ over 40 rows | REQ-FIL-006 (example in 06b)

T-S2-001 | text_date_parsed | input "24.09.2025 0:00:00" | expect 2025-09-24 | REQ-IMP-002 (example in 08)

T-S3-001 | chain_block_without_event | opening ≠ prev closing, no event | expect BLOCK VR-001 | REQ-DOM-002 (example in 02)

T-S4-001 | macro_rejected | upload .xlsm | expect 422 macro_rejected | REQ-TPL-004 (example in 06)

## Implementer briefs (self-contained prompts, each restates 13)

Brief S1: "Implement the fill engine per spec/06b + spec/06 + spec/02. Test-first (13): table-driven + property tests; golden diff vs 10.25. No UI. Done when T-S1-* pass and unbound cells never change."

Brief S2: "Implement import + validation per spec/08 + spec/07 + spec/02. Test-first; each VR has triggering/non-triggering tests. Done when T-S2-* pass."

Brief S3: "Implement period chain/events/lifecycle per spec/02 + spec/05. Test-first; chain invariants property-tested. Done when T-S3-* pass."

Brief S4: "Implement template import/lint/viewer/minimal binding per spec/06 + spec/04. Test alongside (behaviour, not markup). Done when T-S4-* pass."

Brief S5: "Implement suggestions/versioning/migration per spec/06. Test-first. Done when migration diff tests pass."

Brief S6: "Implement backfill + admin per spec/08 + spec/05. Done when backfill reproduces 73 sheets' periods/events."

## Acceptance per slice

Slice done = its test list green + golden diffs pass + docs updated (13 definition of done).
