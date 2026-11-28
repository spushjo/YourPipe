# 06b — Excel fill engine spec

Purpose: step-by-step fill algorithm with worked examples and determinism. Audience: fill-engine implementers. Status: drafted. Dependencies: `02-domain-model`, `06-template-builder-spec`.
Inputs to read: `02-domain-model.md`, `06-template-builder-spec.md`, `schema/bindings.heat-layoutB.json`.

## 1. Algorithm (deterministic)

1. Load asset (immutable .xlsx) → unzip OOXML parts.
2. Resolve bindings against dataset (field/composite/derived/aggregate/table).
3. Expand/shrink tables (§3).
4. Preserve/adjust formulas, merges, conditional formats, validations, print area (§4).
5. Write typed values with formats + RU locale (decimal comma, dd.mm.yyyy) (§5).
6. Emit workbook + fill report (per-binding before/after).

REQ-FIL-001 When filling, the system shall patch only bound cells and preserve all other parts byte-for-byte. Example: fill 10.25 → drawings, printerSettings, unbound cells identical.

REQ-FIL-002 When the same inputs are filled twice, the system shall produce structurally identical output (same cells, formats, merges). Example: two fills of 28 rows → cell-by-cell diff empty.

## 2. Value writing

- Numbers: stored as numbers; format from binding or template cell (e.g. `0.00`).
- Dates: stored as Excel dates; format `dd.mm.yyyy`.
- Text: stored as shared strings; formula-injection neutralised (`=`,`+`,`-`,`@` prefix → `'` escaped).
- Empty policy: blank (default) / zero / keep-template.

REQ-FIL-003 When a text value starts with `=`, the system shall escape it so Excel treats it as text. Example: value `=SUM(A1)` → cell shows `=SUM(A1)` as text, not a formula.

## 3. Table expand/shrink

Overflow: BLOCK (default, fail with `table_overflow`) / INSERT rows / truncate-with-warning. Underflow: blank / zero / hide rows / keep-template-formulas (default for heat).

INSERT shift rules: insert above totals row; ranges ending at table last row extend; merges below shift down by N; print area extends.

REQ-FIL-004 When rows exceed capacity with overflow=BLOCK, the system shall fail with `table_overflow` and the required capacity. Example: 40 rows, capacity 34 → 422 `table_overflow` (need 40, have 34).

## 4. Formulas/merges/CF/validations/print

- Unbound formulas: preserved byte-for-byte.
- Formulas referencing bound cells: listed at import; preserved unless binding mode says platform-value.
- Aggregates mode platform-value: write computed value, replace formula (fixes D3). Mode preserve-formula: keep formula, extend range.
- Merges: preserved; shifted on INSERT per §3. Conditional formats/validations: preserved. Print area: extended on INSERT, else preserved.

REQ-FIL-005 When an aggregate uses platform-value, the system shall write the computed value and drop the template formula. Example: E49 `=SUM(E15:E48)` → `2251.50` (number).

## 5. Worked examples (Layout B, capacity 34)

### 5.1 — 28 daily rows (underflow, keep-template-formulas)
Rows 15–42 filled; rows 43–48 keep template formulas (values from template, typically 0/blank); E49 = Σ(E15:E42) platform value. Golden: `tests/fixtures/28-rows.json`.

### 5.2 — 31 daily rows
Rows 15–45 filled; rows 46–48 preserved; totals over 31 rows. Golden: `tests/fixtures/31-rows.json`.

### 5.3 — 40 daily rows (overflow)
- BLOCK (default): fail `table_overflow`.
- INSERT: 6 rows inserted above row 49; totals row moves to 55; merges below shift +6; E49→E55 = Σ over 40 rows; print area extends. Golden: `tests/fixtures/40-rows.json`.

REQ-FIL-006 When 40 rows are filled with INSERT, the system shall place totals at row 55 with Σ over all 40 rows. Example: E55 = Σ(E15:E54).

## 6. Fill report

JSON: per binding {id, sheet, cell, before, after, status}; table {rows_written, rows_preserved, overflow_action}; warnings. Stored with report snapshot.

REQ-FIL-007 When generation completes, the system shall store a fill report with every binding's before/after. Example: b3 rows_written=28, rows_preserved=6.
