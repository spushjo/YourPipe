# 02 — Domain model

Purpose: define every entity, rule, formula and invariant so implementers never guess a number. Audience: backend + fill-engine implementers. Status: drafted. Dependencies: none.
Inputs to read: `09-research/workbook-analysis.md`, `_state/evidence.md`.

## 1. Glossary (RU/EN, one term per concept)

| Term (EN) | RU | Meaning |
|-----------|----|---------|
| Object (building) | Объект | Building served by one heat meter; holds address, phone, responsible person |
| Device (meter) | Тепловычислитель | Heat calculator (e.g. Эльф-03); model + serial |
| Period | Расчётный период | Billing interval, default 23rd → 23rd (per-object `period_start_day`) |
| Daily row | Суточная строка | One day of raw data: date, hours, volumes, temperatures, heat |
| Counter | Счётчик | Cumulative reading: М1 (t), М2 (t), Q (Гкал), Тш (h) |
| Event | Событие | CounterReset, DeviceReplacement, PeriodSplit, ManualOverride |
| Report | Отчёт | Generated .xlsx + snapshot; lifecycle Draft→Validated→Generated→Submitted→Superseded |
| Template | Шаблон | Imported .xlsx asset + versioned bindings JSON |
| Binding | Привязка | Declaration: which cell/region receives which data field |
| Validation rule | Правило проверки | Predicate over rows/period/chain with severity BLOCK/WARN/INFO |

## 2. Entities and relationships

- Object 1—N Device (current device flagged; history kept).
- Object 1—N Period. Period 1—N DailyRow. Period 1—N Event.
- Period 1—0..1 Report (re-issue creates Superseded chain).
- Template 1—N TemplateVersion (immutable once published). Report pins TemplateVersion.
- User N—M Role (Admin, Operator, Approver, Template editor). API token scoped to user + scopes.

## 3. Period and counter-chain rules

REQ-DOM-001 When a period is created, the system shall set `start_date` to the 23rd of the previous month and `end_date` to the 23rd of the current month (per-object `period_start_day` overrides the 23). Example: object with start_day 23, period 2025-10 → start 2025-09-23, end 2025-10-23.

REQ-DOM-002 When a period's opening counters are set, the system shall require them to equal the previous period's closing counters unless a CounterReset or DeviceReplacement event covers the boundary. Example: prev closing М1=174041.30, new opening М1=171789.80 with no event → BLOCK (VR-001).

REQ-DOM-003 When a CounterReset event is recorded, the system shall allow opening < previous closing and require the event to carry date, reason, and old/new device serials. Example: reset 2022-09-14, old serial S1 → new serial S2, opening М1=4607.40 accepted.

REQ-DOM-004 When a PeriodSplit event is recorded, the system shall create two periods sharing a boundary date (first ends, second starts on the split date) with chained counters. Example: split 2025-09-29 → period A ends 2025-09-29, period B starts 2025-09-29.

REQ-DOM-005 When a DeviceReplacement event is recorded, the system shall link the new device to subsequent periods and keep the old device for history. Example: replacement 2026-05-25 → periods from 2026-06 onward reference new device.

REQ-DOM-006 When a ManualOverride is recorded, the system shall store actor, timestamp, field, old value, new value and reason, and mark the period as overridden. Example: operator corrects Q by +0.5 Гкал with reason "device fault" → audit entry created.

## 4. Formulas (units, precision, rounding)

All stored values are decimal; display rounding never changes stored values. Rounding mode: half-up to stated decimals.

| ID | Formula | Units | Precision |
|----|---------|-------|-----------|
| F1 | `closing.m1 = opening.m1 + Σ daily.m1` | t | 2 dp |
| F2 | `closing.m2 = opening.m2 + Σ daily.m2` | t | 2 dp |
| F3 | `closing.q = opening.q + Σ daily.q` | Гкал | 3 dp |
| F4 | `closing.hours = opening.hours + Σ daily.hours` | h | 0 dp |
| F5 | `daily.imbalance = daily.v1 − daily.v2` | m³ | 2 dp |
| F6 | `daily.dt = daily.t1 − daily.t2` | °C | 2 dp |
| F7 | `daily.q_est = daily.v1 × ρ(t1) × (t1−t2) / 1000` (check only) | Гкал | 3 dp |
| F8 | `period.q_total = Σ daily.q` | Гкал | 3 dp |

REQ-DOM-007 When computing F1–F8, the system shall round half-up to the stated decimals and store the rounded value. Example: Σ daily.m1 = 2251.499999 → stored 2251.50.

ρ(t) (density, kg/m³) = 1000 − 0.3×(t−60) for 40≤t≤110, linear; outside → validation WARN (VR-012). Example: t1=72.71 → ρ=996.09.

## 5. Invariants + enforcing mechanism

| Invariant | Mechanism |
|-----------|-----------|
| No overlapping periods per object | DB exclusion (SQLite trigger / Postgres exclusion constraint) + service check |
| `end_date > start_date` | DB CHECK + service check |
| Closing = opening + Σ (F1–F4) | Service check at generation; golden test |
| Daily dates unique + sorted within period | DB UNIQUE(object, date) + service check |
| Published template version immutable | DB: no UPDATE on published rows (trigger) + service check |
| Report snapshot immutable after Generated | DB trigger + content hash (SHA-256) |
| Every BLOCK override logged | Audit log table, append-only |

REQ-DOM-008 When a period overlaps another period of the same object, the system shall reject the write with error `period_overlap`. Example: creating 2025-09-23→2025-10-23 when 2025-10-01→2025-10-23 exists → 409.

## 6. Data catalogue (typed, per report type)

Heat v1 dataset: `object.*` (organisation, address, phone, responsible), `device.*` (model, serial), `period.*` (monthName, year, start_date, end_date, code), `counters.opening.*`, `counters.closing.*`, `daily.*` (date, hours, v1, v2, m1, m2, t1, t2, q, imbalance, dt), `agg.*` (sums/avgs). Custom fields: extension point only (A11).

REQ-DOM-009 When a binding references an unknown dataset path, the system shall fail binding validation with `unknown_source`. Example: `daily.nonexistent` → error listing valid paths.
