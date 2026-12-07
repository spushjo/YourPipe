# 02 — Domain model, glossary and invariants (Phase 1)

## 2.1 Bounded contexts

```mermaid
flowchart LR
  subgraph Registry
    ORG[Organization] --> OBJ[MeteringObject]
    GRP[ObjectGroup] --> OBJ
    OBJ --> DA[DeviceAssignment]
    DEV[Device] --> DA
  end
  subgraph Ingestion
    UP[Upload] --> UF[UploadFile]
    UF -->|adapter| REC[DailyRecord]
  end
  subgraph Reporting
    PR[PeriodRule] --> PER[Period]
    PER --> REP[Report]
    REP --> RV[ReportVersion]
    EV[ChainEvent] --> REP
  end
  subgraph Templates
    TPL[TemplateWorkbook] --> PROF[TemplateProfile]
    PROF --> PV[ProfileVersion]
  end
  REC --> REP
  PV --> RV
  OBJ --> PR
  OBJ --> PROF
```

## 2.2 Glossary

| Term (RU) | Canonical name | Meaning in this system | Certainty |
|---|---|---|---|
| Тепловычислитель | `Device` | Heat computer identified by model + serial number. | Certain |
| Посуточный архив | `DailyArchive` | Device export with one record per 24 h interval. | Certain |
| Объект | `MeteringObject` | A building or metering point for which reports are made. It has an address, contract and organisation. | Certain |
| Управляющая организация | `Organization` | The managing company named in the title block. | Certain |
| Договор № | `contract_number` | Supply contract number printed in the title block. | Certain |
| Отчётный период | `Period` | A half-open interval of record stamps `(start, end]` that a report covers (see 2.4). | Certain (structure); semantics AQ-01 |
| Наработка | `uptime_h` | Hours of normal operation within the interval, 0–24. | Certain |
| Причина ненаработки | `status_codes` | Set of codes explaining non-operation (`Ok` = none). | Certain (structure); meaning AQ-04 |
| Q1_под | `heat_gcal` (circuit 1) | Heat energy for the interval, Gcal. Displayed as `Qот, Гкал`. | Probable, AQ-03 |
| V1_под / V1_обр | `vol_supply_m3` / `vol_return_m3` | Volume in the supply / return pipe, m³. | Certain from labels |
| T1_под / T1_обр | `temp_supply_c` / `temp_return_c` | Average temperature in the supply / return pipe, °C. | Certain from labels |
| М1 / М2 | `mass_supply_t` / `mass_return_t` | Mass, t. The examples set М = V (1 m³ = 1 t). | Assumption AQ-02 |
| dt | `temp_delta_c` | t1 − t2. | Certain (formula) |
| Погрешность расходомеров | `flow_imbalance_m3` | V1 − V2 per day (formula in the template). | Certain (formula) |
| Ти, Тш, Тн | `t_i_h`, `t_sh_h`, `t_n_h` | Time counters in hours. The examples map Тш ← Наработка and set Ти and Тн to 0. | Uncertain, AQ-06 |
| НС, ДС | `ns`, `ds` | Constant 0 in the examples. Possibly abnormal-situation flags. | Uncertain, AQ-07 |
| _2 suffix, Vc | circuit 2 channels | Second measurement circuit / auxiliary volume. Not displayed in the example template. | Uncertain, AQ-08 |
| Канонический канал | `ChannelCode` | Device-independent name of a measured quantity (table 2.3). | Defined here |
| Профиль шаблона | `TemplateProfile` | A learned, versioned description of the regions of a report template and of their field bindings. | Defined here |
| Привязка | `Binding` | A rule that a template field displays a canonical value, a constant or an expression. | Defined here |
| Цепочка счётчиков | `CounterChain` | The ordered reports of one object, where each opening value equals the previous closing value. | Defined here |
| Событие цепочки | `ChainEvent` | Reset, device replacement, split or opening override. Only these may break continuity. | Defined here |

## 2.3 Canonical channel catalogue

Channels are data, stored in the `channels` table and seeded from `config/channels.json`. Adapters and profiles reference the code. The display label comes from i18n.

| Code | Unit | Kind | Aggregation default | Cumulative counter? |
|---|---|---|---|---|
| `uptime_h` | h | numeric | SUM | yes (feeds Тш by default; AQ-06) |
| `status_codes` | — | code-set | — | — |
| `heat_gcal` | Gcal | numeric | SUM | yes (Q) |
| `vol_supply_m3` | m³ | numeric | SUM | yes |
| `vol_return_m3` | m³ | numeric | SUM | yes |
| `mass_supply_t` | t | numeric, derived | SUM | yes (М1) |
| `mass_return_t` | t | numeric, derived | SUM | yes (М2) |
| `temp_supply_c` | °C | numeric | AVERAGE | no |
| `temp_return_c` | °C | numeric | AVERAGE | no |
| `temp_delta_c` | °C | derived | AVERAGE | no |
| `flow_imbalance_m3` | m³ | derived | AVERAGE (as in examples; AQ-09) | no |
| `aux_volume_m3` | m³ | numeric | SUM | no |

Each channel exists per `circuit` (1..n). Derived channels are defined by `DerivationRule` records, for example `mass_supply_t = vol_supply_m3 × density`, with a configurable density whose default is 1.0 t/m³ (AQ-02). An adapter may emit additional channels with codes `x_<adapter>_<slug>`. They are stored and shown, but never bound automatically.

## 2.4 Entities (logical)

* **Organization** {id, name, inn?}
* **ObjectGroup** {id, name, profile_id?, period_rule?, settings overrides}
* **MeteringObject** {id, code (unique, user-defined), organization_id, group_id?, address, contract_number?, responsible_person?, period_rule?, profile_id?, timezone (IANA, default from settings), active}
* **Device** {id, model, serial, adapter_id?} with unique (model_normalized, serial)
* **DeviceAssignment** {object_id, device_id, valid_from (record stamp), valid_to?}. No two active assignments may overlap for the same device or for the same object.
* **Upload / UploadFile** {sha256, filename, size, detected adapter, encoding, dialect, device model+serial, matched object, status}
* **DailyRecord** {device_id, circuit_values, stamp (local naive datetime, aligned to 00:00), interval_hours (24), status_codes (set), upload_file_id, source_row}. Values are stored per channel as decimal strings.
* **PeriodRule** {anchor_day 1..28 or `last`, stamp_semantics = `interval_end` | `interval_start`, label_rule = `end_month` | `start_month`, naming pattern, allow_partial}
* **Period** {object_id, billing_month (YYYY-MM), seq (1..n within the month), start_stamp (exclusive), end_stamp (inclusive), boundary_source = rule | override(reason)}
* **ChainEvent** {object_id, type = `reset` | `replacement` | `split` | `opening_override`, effective_stamp, payload (new serial, new opening values, reason), author, created_at}
* **Report** {object_id, period, status, current_version}. **ReportVersion** {n, profile_version_id, input_hash, opening values, closing values, totals, output blob, validation summary, recalc result, supersedes}
* **TemplateWorkbook** {blob, sample sheet}. **TemplateProfile** {scope = object | group | default, name}. **ProfileVersion** {n, json (schema in 06 §6.5), sha256, status = draft | active | retired, confirmed_by}
* **ValidationResult** {scope (upload_file | record | report_version | profile_version), rule_id, severity, params, location, acknowledged_by?, ack_comment?}

## 2.5 Report lifecycle

```mermaid
stateDiagram-v2
  [*] --> Draft: generate
  Draft --> Draft: regenerate (new data/profile)
  Draft --> Validated: no blocking results
  Validated --> Draft: inputs changed
  Validated --> Final: finalize (all warnings acknowledged, reconciliation passed)
  Final --> Superseded: regenerate creates version n+1
  Final --> Stale: predecessor closing changed
  Stale --> Superseded: cascade regenerate
  Superseded --> [*]
```

## 2.6 Invariants (each enforced by code and covered by tests)

| ID | Invariant | Enforced by | Tests |
|---|---|---|---|
| INV-01 | Within a report, every stamp in `(start, end]` appears exactly once, or the report is not Final. | VR-040, VR-021, FR-081 | TC-112, TC-101, TC-126 |
| INV-02 | opening(n+1) = round_policy(closing(n)) for every cumulative counter, unless a ChainEvent at the boundary defines new opening values. | VR-045, FR-030, FR-032 | TC-156, TC-158, TC-600 |
| INV-03 | closing = opening + Σ daily values of the counter's source channel, computed in decimal. | FR-055, NFR-003 | TC-306, TC-903 |
| INV-04 | closing ≥ opening for every cumulative counter whose source channel is non-negative. | VR-046 | TC-118, TC-607 |
| INV-05 | Every total in the generated workbook, after recalculation, equals the independent decimal calculation within tolerance (abs 1e-9, rounded to the profile's display decimals + 6). | VR-071 | TC-319, TC-601 |
| INV-06 | Aggregate ranges in the totals row cover exactly the data rows of the report, identically for all columns. | VR-072 | TC-315 |
| INV-07 | Generation is a pure function of (records, opening values, object fields, profile version, generator version). Equal inputs give an equal content hash. | FR-061 | TC-312, TC-602 |
| INV-08 | Record order and file order do not change the canonical set or the report. | FR-020 | TC-603 |
| INV-09 | Splitting a period at any stamp preserves Σ and the final closing values. | FR-027 | TC-604 |
| INV-10 | No two Final, non-superseded reports of one object cover the same stamp. | FR-024 | TC-115, TC-116 |
| INV-11 | Cells outside the bindings are byte-identical in style, merge and value to the template sample sheet, except regions with policy `clear` and rows inserted or cleared by FR-053. | VR-073 | TC-313 |
| INV-12 | A Final report version is immutable. Any change creates a new version. | FR-070 | TC-408 |
| INV-13 | A device serial is assigned to at most one object at any stamp. | FR-017 | TC-405 |

## 2.7 Worked example (fixture FX-CSV-ELF-1, rule anchor 23 / `interval_end` / `end_month`)

* Billing month 2026-11 → period stamps (2026-10-23 00:00, 2026-11-23 00:00], i.e. 31 expected stamps 24.10 … 23.11. Displayed start date 23.10.2026 and end date 23.11.2026 (the end displays the last stamp, consistent with the examples' end-date formula pointing to the last data row).
* The CSV provides stamps 20.10 … 22.11. Stamps 20.10–23.10 lie outside the period (VR-042). They belong to the previous period and are checked for overlap (VR-043/VR-044). Stamp 23.11 is missing, so VR-041 is raised (blocking for Final; a Draft may be generated).
* Label `11.26`, from the naming pattern `{MM}.{YY}` with month = end month.
