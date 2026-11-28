# 08 — Import spec

Purpose: channels, parsers, normalisation, auto-detect, error model, backfill algorithm. Audience: import implementers. Status: drafted. Dependencies: `02-domain-model`, `07-validation-rules`.
Inputs to read: `02-domain-model.md`, `07-validation-rules.md`.

## 1. Channels

Upload (.xlsx/.csv) + clipboard grid paste, behind pluggable parser registry (A1). Manual day entry (single-row form). All channels produce the same normalised `DailyRow` set.

REQ-IMP-001 When a file is uploaded, the system shall parse it with the registered parser for its extension. Example: `.csv` → CSV parser; `.xlsx` → XLSX parser.

## 2. Normalisation rules

- Text dates: parse `dd.mm.yyyy [h:mm:ss]` → date (REQ-IMP-014 template). Example: `"24.09.2025 0:00:00"` → 2025-09-24, no warning.
- Decimal comma: `3,63` → 3.63. Example: `"3,63"` → 3.63.
- Reason codes: map to enum {Ok, Vпод_min, Vобр_min, Tпод_Тобр, …}; numeric 24 → `unknown_numeric` + VR-013. Example: `24` → enum `unknown`, WARN.
- Unknown columns (Vc, _2): import + store, do not render (A9). Example: Vc value stored, not bound.

REQ-IMP-002 When an imported row's date is text, the system shall parse it as dd.mm.yyyy [h:mm:ss] and store a date. Example: input V = "24.09.2025 0:00:00" → stored date 2025-09-24, no warning.

## 3. Column auto-detect + mapping

Header matching (RU synonyms) proposes mapping; user confirms. Unmapped columns → stored as raw extras.

REQ-IMP-003 When headers match known labels, the system shall propose the mapping and require confirmation. Example: header "Наработка" → proposal hours.

REQ-IMP-009 When header labels and data disagree (e.g. "Наработка" column holds Q values, as in 06.22 where X holds Q and E15='=W15'), the system shall flag VR-012 and require operator confirmation of the mapping. Example: 06.22 X values ≈79 (Q-like) under "Наработка" → WARN + confirm.

## 4. Row-level error model

Per-row: {row, field, code, message RU, fix}. Errors block confirm; warnings allow with override. Fix-in-place in wizard.

REQ-IMP-004 When a row fails normalisation, the system shall list it with field + RU message + fix action. Example: row 7 date "32.13.2025" → `invalid_date`, "Неверная дата", fix: edit.

## 5. Legacy-workbook backfill algorithm

1. Detect layout per sheet (A: header tраб/V1/V2…; B: Причина/Наработка…).
2. Parse sheet name → period (MM.YY + suffix → split suggestion).
3. Extract counters B9/F9…/B10/F10… + daily raw zone V:AF (or V:AC for A).
4. Normalise (dates, decimals, reasons).
5. Chain periods; detect resets (opening < prev closing) → propose events.
6. Detect splits (same MM.YY, chained counters) → propose PeriodSplit.
7. Run validation (07); present review; confirm → create periods/events.

REQ-IMP-005 When backfilling, the system shall detect layout A vs B by raw header and apply the matching parser. Example: sheet 06.21 header tраб → Layout A parser.

REQ-IMP-006 When a counter drop is detected, the system shall propose a CounterReset event. Example: 09.22 opening 4607.40 < prev 67745.33 → proposal.

REQ-IMP-007 When two sheets share MM.YY with chained counters, the system shall propose a PeriodSplit. Example: 10.25 + 10.25 2 → split at 2025-09-29.

REQ-IMP-008 When a period is missing (08.22), the system shall flag a gap and require an event or explicit skip. Example: gap 2022-07-23→2022-09-14 → BLOCK until event/skip.
