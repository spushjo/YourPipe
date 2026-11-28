# 07 — Validation rules

Purpose: one entry per rule (VR template) covering D1–D14 + plausibility. Audience: validators + UX. Status: drafted. Dependencies: `02-domain-model`.
Inputs to read: `02-domain-model.md`, `09-research/workbook-analysis.md`.

## VR-001 Chain continuity
Severity: BLOCK. Maps to: D8 / REQ-DOM-002. Detects: opening ≠ prev closing without event. Scope: chain. Message RU: "Начальные показания не совпадают с предыдущими конечными." Fix: guided (create event). Override: no. Example triggers: backfill 09.22 without reset event. Example clean: 10.25 opening 171789.80 = 09.25 closing.

## VR-002 Period dates sane
Severity: BLOCK. Maps to: D1. Detects: B9/B10 typos — end ≤ start, or gap > 45 days, or start ≠ prev end without split event. Scope: period. Message RU: "Даты начала/окончания периода некорректны." Fix: guided. Override: no. Triggers: `10.23 2!B9=2023-09-02` (day/month swap). Clean: 10.25 2025-09-23→2025-10-23.

## VR-003 Closing date = last daily date
Severity: BLOCK. Maps to: D2. Detects: closing date ≠ max(daily.date). Scope: period. Message RU: "Дата окончания не совпадает с последней датой." Fix: one-click (set to last daily). Override: no. Triggers: any sheet where B10 hand-link ≠ last row. Clean: 12.25 B10=2025-12-23 = last daily.

## VR-004 Totals recomputed
Severity: WARN. Maps to: D3. Detects: template totals formula truncated (`Q15:Q41`) or `AVERAGE(SUM())`. Scope: period. Message RU: "Итоговая формула усечена; пересчитано платформой." Fix: one-click (platform-value). Override: yes (logged). Triggers: all 73 sheets Q49. Clean: platform Σ over full range.

## VR-005 Date stored as date
Severity: WARN. Maps to: D4. Detects: raw date cell is text. Scope: row. Message RU: "Дата записана текстом; преобразовано." Fix: one-click (parse dd.mm.yyyy). Override: yes. Triggers: 1521 text dates. Clean: datetime cells.

## VR-006 Lag-copy rows
Severity: WARN. Maps to: D5. Detects: ≥2 consecutive rows with identical (q,v1,v2,t1,t2) as the 2 rows before (exact copy). Scope: period. Message RU: "Строки выглядят скопированными с предыдущих." Fix: guided (confirm or correct). Override: yes (logged). Triggers: 12.25 rows 43–44 = 41–42. Clean: 10.25 rows all distinct.

## VR-007 Stray data outside print area
Severity: WARN. Maps to: D6. Detects: non-empty cells outside declared print area (AL:AU). Scope: period. Message RU: "Обнаружены данные вне печатной области." Fix: guided (exclude). Override: yes. Triggers: AL18=2022-07-01 block. Clean: sheets with data only in B:AF.

## VR-008 Sheet name parseable
Severity: INFO. Maps to: D7. Detects: sheet name not matching MM.YY(+suffix). Scope: period. Message RU: "Имя листа не распознано; предложено MM.YY." Fix: guided. Override: yes. Triggers: `'1023 '`, `'1124'`. Clean: `'10.25'`.

## VR-009 Missing period / reset without event
Severity: BLOCK. Maps to: D8. Detects: gap in period sequence or counter drop without event. Scope: chain. Message RU: "Пропущен период или сброс счётчика без события." Fix: guided (create event). Override: no. Triggers: missing 08.22; resets 09.22/06.26. Clean: continuous chain.

## VR-010 Header complete
Severity: WARN. Maps to: D9. Detects: empty contract no., missing month/year, stale month name. Scope: period. Message RU: "Шапка заполнена не полностью." Fix: guided. Override: yes. Triggers: 04.22 K1=`март` stale. Clean: 10.25 K1=`октябрь`, L1=`2025 г.`.

## VR-011 Mass vs volume flagged
Severity: WARN. Maps to: D10. Detects: М1 == V1 exactly for all rows while flag `legacy_mass_equals_volume` on. Scope: period. Message RU: "М1 равен V1 (объём); проверьте единицы." Fix: none (flag). Override: yes. Triggers: 10.25 K=Z. Clean: flag off or М1≠V1.

## VR-012 Energy-per-tonne band (plausibility)
Severity: WARN. Maps to: plausibility. Detects: daily Q/V1 outside [0.001, 0.05] Гкал/м³ OR |Q − Q_est|/Q_est > 10% (F7). Scope: row. Message RU: "Тепло не согласуется с объёмом и температурами." Fix: guided. Override: yes (logged). Triggers: 06.22 Q/V1≈0.99. Clean: 10.25 Q/V1≈0.004, Q_est within 3%.

## VR-013 Reason code normalised
Severity: WARN. Maps to: D11. Detects: numeric reason (e.g. 24) or free-text code. Scope: row. Message RU: "Причина ненаработки не распознана." Fix: guided (map to enum). Override: yes. Triggers: 503 numeric reasons. Clean: `Ok`, `Vпод_min;Vобр_min;`.

## VR-014 Always-zero columns
Severity: INFO. Maps to: D12. Detects: bound column always 0 (V3/М3/t3/Qг/Тн/НС/ДС). Scope: period. Message RU: "Колонка всегда нулевая; возможно, не используется." Fix: none. Override: yes. Triggers: Q15=AH15 empty. Clean: non-zero columns.

## VR-015 Locale format
Severity: INFO. Maps to: D13. Detects: number_format `mm-dd-yy` or inconsistent decimals. Scope: period. Message RU: "Формат даты/чисел не соответствует RU." Fix: one-click (dd.mm.yyyy). Override: yes. Triggers: B15 `mm-dd-yy`. Clean: `dd.mm.yyyy`.

## VR-016 Single source of truth
Severity: INFO. Maps to: D14. Detects: duplicated formulas across sheets (informational; platform bindings replace). Scope: chain. Message RU: "Формулы продублированы; используются привязки." Fix: none. Override: yes. Triggers: all sheets. Clean: n/a (informational).

REQ-VAL-001 When a BLOCK rule triggers, the system shall prevent generation until fixed or (where allowed) overridden with a logged reason. Example: VR-001 triggers → Generate disabled with link to fix.
