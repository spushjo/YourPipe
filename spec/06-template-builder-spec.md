# 06 — Template builder spec

Purpose: make the binding model exact (entities, schema, addressing, versioning, lint, suggestions, safety nets, migration). Audience: template-builder + fill-engine implementers. Status: drafted. Dependencies: `02-domain-model`.
Inputs to read: `02-domain-model.md`, `10-adr/ADR-002-fill-vs-datazone.md`, `10-adr/ADR-004-addressing.md`, `10-adr/ADR-005-expression-language.md`.

## 1. Entities

Template (id, name, created_by, created_at) 1—N TemplateVersion (id, template_id, version int, asset_hash, bindings_json, status draft|published, published_at, published_by). Asset: immutable .xlsx blob (SHA-256). Bindings: versioned JSON validated against `schema/template-binding.schema.json`.

REQ-TPL-001 When a template version is published, the system shall make it immutable (no UPDATE/DELETE). Example: publish v3 → any edit creates v4 draft.

## 2. Binding kinds (exact)

| Kind | Meaning | Key properties |
|------|---------|----------------|
| field | one cell ← one value | sheet, cell, source path, formatter, empty policy, type check |
| composite | one cell ← text with tokens | sheet, cell, text with `{{path}}`, escaping `\{{`, per-token formatter |
| table | repeating region ← dataset rows | sheet, anchor, orientation rows|columns, capacity, column map, overflow, underflow |
| aggregate | cell ← fn of table column | sheet, cell, fn sum|avg|min|max|count, of, mode platform-value|preserve-formula |
| derived | cell ← expression | sheet, cell, expression (grammar §5), formatter |
| sheet | sheet-level behaviour | name pattern `{{period.code}}`, repeat per period, print-area adjust |
| preserve | explicitly untouched | default for everything unbound |

REQ-TPL-002 When a binding's source path is unknown, the system shall reject it with `unknown_source`. Example: `daily.foo` → error with valid paths.

## 3. Addressing (ADR-004)

Primary: A1 (`sheet!cell` / `sheet!anchor`). Alternative: named range. Migration on re-import matches by (sheet, anchor text, style fingerprint) and shows a diff; never auto-applies.

REQ-TPL-003 When a template is re-imported with shifted rows, the system shall propose migrated bindings with a diff and require confirmation. Example: table moved B15→B17 → proposal shows B15→B17 for 14 bindings, user confirms.

## 4. Import lint rules

Reject: .xlsm/macros, XXE, ZIP bomb (expansion >100× or >50 MB), external links (flag, strip on fill). Warn: drawings/charts (rendered as placeholders), protected sheets, hidden rows/cols, formulas referencing bound cells (listed), merged cells inside table rows, capacity < typical period length (34 vs 31).

REQ-TPL-004 When an uploaded file is .xlsm, the system shall reject it with `macro_rejected`. Example: `form.xlsm` → 422.

## 5. Expression grammar (ADR-005)

`expr := term (('+'|'-') term)*`; `term := factor (('*'|'/') factor)*`; `factor := number | path | agg(path,fn) | '(' expr ')'`. Paths: `counters.opening.m1`, `period.*`, `object.*`, `device.*`, `agg(b3.K,sum)`. Units checked; `/0` → validation error. Deterministic, no functions/loops/IO.

REQ-TPL-005 When an expression divides by zero, the system shall fail generation with `expr_div_zero`. Example: `a / 0` → 422 with binding id.

## 6. Auto-suggestions (never silent)

Header text matching field labels (RU synonyms: Дата→date, Наработка→hours, V1→v1…), formula rows, repeated-style rows, merged-cell composites. Shown as proposals; applied only on explicit accept.

REQ-TPL-006 When a header cell matches a field label, the system shall propose (not apply) the binding. Example: header "Дата" → proposal `B15←daily.date` with confidence.

## 7. Safety nets

Overlapping bindings; required fields unbound; bound cell already holding content; capacity vs period length + overflow outcome; formulas referencing bound cells; merged cells in table rows; hidden rows/cols; protected sheets; type/format mismatch; test fill with before/after diff + coverage map.

REQ-TPL-007 When two bindings overlap, the system shall block publish with `binding_overlap`. Example: field B15 + table anchor B15 → error.

## 8. Test fill

Run fill with sample dataset; show before/after cell diff + binding-coverage map (bound/unbound/preserved). No publish without a passing test fill.

REQ-TPL-008 When test fill runs, the system shall produce a diff for every bound cell. Example: 28 rows → B15:B42 filled, B43:B48 preserved, E49=Σ.

## 9. Versioning + pinning

Draft → published (immutable). Report pins version. Changing bindings on a template with submitted reports creates a new version. Upgrade is explicit with diff.

REQ-TPL-009 When a report is generated, the system shall pin the template version id. Example: generate with v3 → report stores v3; v4 publish does not affect it.
