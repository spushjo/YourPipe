# 09 — Assumptions and open questions

Each entry gives:

* the conservative default the system ships with;
* the impact if that default is wrong;
* how to change it without code.

"Owner" is the role that must answer. Open questions block nothing in the MVP because every default is configurable.

| ID | Topic | Evidence | Conservative default | Impact if wrong | How to change | Owner |
|---|---|---|---|---|---|---|
| AQ-01 | Meaning of a daily stamp (does D 0:00 cover day D−1 or day D?) | The start date is the 23rd while the first stamp is the 24th (01 §1.3.3) | `stamp_semantics = interval_end`: stamp D covers D−1; displayed start = first stamp − 1 day | Displayed dates shift by one day; the period selection shifts by one record | Period rule per object or group (FR-003) | Domain owner |
| AQ-02 | М1 = V1, i.e. 1 m³ = 1 t | The display mass columns reference the same raw volume columns as the volume columns | Derivation `mass = volume × density` with density 1.0 | Mass and its cumulative counter are wrong by the density factor (≈ 2–3 % at 75 °C) | `channels`/derivation density per profile or object (settings `derive.density_supply`, `derive.density_return`) | Domain owner / regulator |
| AQ-03 | `Q1_под` is the heat energy reported as `Qот, Гкал` | Display `Qот` references `Q1_под`; the counter Q is chained from it | Bind `heat_gcal` (from `Q1_под`) to Qот and the Q counter | Wrong energy column if the device distinguishes heating and hot water | Profile binding (FR-044) | Domain owner |
| AQ-04 | Meaning of the status codes `Vпод_min`, `Vобр_min`, `Tпод_Тобр` | Observed with uptime < 24 and also with 24 | Class `other`, `affects_totals = include`, warning VR-026 lists them; descriptions left empty | Totals or averages may need to exclude or adjust these days | Status-code dictionary (FR-083) | Domain owner |
| AQ-05 | Whether zero-uptime days (summer, 06.26) count in temperature averages | The example averages included all formula rows | Include every delivered day (INC-09) | Averages too low in the shoulder season | `affects_totals = exclude_from_averages` per code | Domain owner |
| AQ-06 | Meaning of Ти, Тш, Тн | Тш ← Наработка; Ти and Тн are constant 0; the signature block mentions energy "за период нештатных ситуаций (Тн)" | Тш = Σuptime; Ти = 0 and Тн = 0 as constants marked "not measured"; no derivation of Тн = 24 − uptime | Regulatory report may require Ти = Σuptime and Тн = Σ(24 − uptime) | Profile bindings: switch Ти to `channel uptime_h` and Тн to `expression 24 - ch(uptime_h)` | Domain owner / regulator |
| AQ-07 | Meaning of НС and ДС | Constant 0 in all rows | Constants 0 ("not measured") | Abnormal-situation counts missing | Profile binding to a status-derived expression once defined | Domain owner |
| AQ-08 | Circuit 2 (`Причина ненаработки_2`, `Наработка_2`) and `Vc` | Not displayed in the template; `Vc` is 0 or 0.1 | Stored and validated, not displayed | Missing data for a second circuit (e.g. hot water) | Bind in the profile; add display columns to the template | Domain owner |
| AQ-09 | Whether "Погрешность расходомеров" should be averaged, summed or expressed in % | The template uses AVERAGE of daily V1 − V2 | AVERAGE of daily V1 − V2 (as the template, minus the zero-row skew) | Misleading accuracy indicator | The binding's `agg` in the profile | Domain owner |
| AQ-10 | Rules of Методика №99/пр (п.61) for abnormal situations | Only the citation in the signature block | **No rule from the Методика is encoded.** The Тн energy cell is static (0) | Reports may be non-compliant if the inspector expects calculated Тн energy | A future rule pack; until then the profile can bind a manual value per report (override field) | Regulator / legal |
| AQ-11 | Carry-over rounding of counters between reports | Тш always rounded to integer hours; one-off rounding of М/Q at 06.26 → 07.26 | Exact carry for М1, М2 and Q; Тш 0 decimals half-up in the fixture profile; the system default is exact for all | Opening values differ by the rounding residue → VR-045 noise | Per-counter `carry_decimals`/`carry_rounding` (FR-033) | Domain owner |
| AQ-12 | Which month label a period gets | The `10.25` sheet holds September stamps; `11.25` ends 23.11 | `label_rule = end_month` | Wrong sheet names | Period rule (FR-003) | Domain owner |
| AQ-13 | Whether a period missing its last day may be finalised | The CSV ends one stamp short of the 11.26 period | Not allowed (VR-041 blocks finalisation); a draft is allowed; a split is allowed | Delay in report delivery | `period.allow_partial_final` setting (default false) | Domain owner |
| AQ-14 | The contract number and the phone and responsible person in the address line | Contract number empty in all sheets; the address line holds a phone number | Object fields; VR-052 warns if empty; phone is part of the address-line template string | Missing information on official forms | Object registry | Operator |
| AQ-15 | Whether foreign data blocks (2022 data in AL:AU) are needed | Unreferenced, identical on all sheets | Policy `clear` | A hidden helper table lost | Foreign-region policy `keep` in the profile | Operator |
| AQ-16 | The device settings table (rows of 0) | All 0, one blank | Static (copied from the template) | Settings not shown if they should come from the device | Bind cells to object fields or constants in the profile | Domain owner |
| AQ-17 | Placeholder rows (`10.26 2` 22.10/23.10) | Values duplicate 20.10/21.10 | Never fabricate rows: missing data → VR-040; conflicting data → VR-044 | — (strictly more conservative than the manual process) | `gaps.policy = render_blank` for visible gaps without fabricated values | Domain owner |
| AQ-18 | Timezone of the device archive | No offset in the files | Naive local time of the object (ADR-10) | Only matters for cross-timezone comparisons; none planned | Object `timezone` | Admin |

## 9.1 Risk register

| ID | Risk | Mitigation |
|---|---|---|
| R-01 | 3x-ui is GPL-3.0; copying code would impose GPL on the product | Reuse patterns only. No code or assets copied. A code review checklist item; a license scanner (`go-licenses`) in CI |
| R-02 | LibreOffice and Excel results differ for some functions | Only SUM, AVERAGE, MIN, MAX and arithmetic are generated. Reconciliation against an independent calculation; a manual Excel check per release (TC-904) |
| R-03 | Excelize changes styles or merges on save | Structural diff VR-073 on every report; golden fidelity tests |
| R-04 | Heuristic learning misclassifies an unusual template | Confidence thresholds, mandatory confirmation, test-run diff, VR-067 fail-loud, the robustness suite |
| R-05 | Wrong domain defaults (AQ-01…AQ-10) | Configurable; listed in every report's preview as "assumptions in effect" (profile notes) |
| R-06 | Real PII leaking into logs or repos | Logging redaction, PII scan TC-906, fixtures confined to `testdata/fixtures/real/` |
