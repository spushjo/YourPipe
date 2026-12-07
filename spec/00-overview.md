# 00 — Overview: heat-journal report automation ("YourPipe")

> Spec version 1.0 · 2026-12-07 · Documents 00–09 plus `_evidence/` (analysis scripts and the consistency checker).

## Executive summary (one page)

**Problem.** For every building, staff copy a heat computer's daily archive (CSV) into a 13+-sheet Excel journal, drag formulas, fix dates, carry counter values by hand and print the result. The two examples show that this manual process has already produced wrong numbers:

* averages are understated by up to **58.6 °C**, because unused formula rows count as zeros (01 §1.5: `10.25` t1 shows 13.53 instead of 72.17). Only 1 of 13 sheets has correct averages;
* placeholder rows were copied into a finished report, overstating М1 by 48.8 t (01 §1.6);
* summary dates are stale on 2 sheets, and one data row is mis-dated by a month;
* a formula column points to an empty column, and totals mix ranges and nest aggregates;
* a counter reset at 06.26 has no record.

**Solution.** A self-hosted web app, built as one Go binary with an embedded Vue 3 UI and SQLite, in the style of 3x-ui. It turns raw device exports into finished monthly `.xlsx` reports through a **three-layer pipeline**:

1. **Source adapters** turn any export (encoding, delimiter, decimal and date format, title line, circuits, column set) into a **canonical daily archive**. Adapters are declarative JSON descriptors. The Эльф daily CSV is the first one.
2. The **canonical model plus 52 validation rules** (VR-001…VR-075). Each rule has an ID, a severity and ru/en messages. They cover continuity, monotonic counters, gaps and duplicates, uptime > 24 h, negatives, unknown status codes, and reconciliation of the generated workbook.
3. **Template profiles**, learned from any finished `.xlsx` by semantic anchors (labels, synonyms, units, formula patterns), never cell addresses. Low-confidence bindings must be confirmed. Profiles are versioned per object or group. Reports are produced by **cloning the template and injecting values and live formulas**, which preserves formatting and merges. Totals always cover exactly the data rows, and unused rows are cleared.

The business workflow covers:

* an object registry and auto-matching by device serial;
* periods from configurable rules (the example customer's 23rd-to-22nd rule is configuration, not code);
* overlap, gap, duplicate and mid-month split strategies;
* opening counters chained from the previous report, with audited overrides and reset or replacement events;
* batches for thousands of objects;
* preview, history and regeneration with stale-successor cascade.

Every generated workbook is recalculated by headless LibreOffice and compared cell by cell with an independent decimal calculation. A mismatch blocks finalisation (**fail loudly**, NFR-014).

**Quality approach.** TDD with 206 catalogued test cases across unit, property-based (rapid), golden (from the attached files), layout-robustness mutations, integration, E2E (Playwright) and NFR tests. They are delivered in 22 red-green-refactor slices (08). A script (`_evidence/check_spec.py`) proves in CI that every requirement has acceptance criteria and tests, that every test is planned in exactly one slice, that every inconsistency found has a resolution, and that no requirement names a cell address.

**Key open questions** (09): the meaning of Ти/Тш/Тн, НС/ДС and the status codes; the density behind М = V; and which Методика №99/пр rules apply. Each ships with a conservative, configurable default. None is guessed silently.

## Requirement-to-test traceability (summary)

The table below is generated from 04 and 05 by `check_spec.py --matrix`. Levels: U unit, P property, G golden, R robustness, I integration, E E2E, N non-functional.

<!-- MATRIX:BEGIN -->
| Requirement | Title | Phase / severity | Test cases | Levels |
|---|---|---|---|---|
| FR-001 | Object registry | MVP | TC-123, TC-400, TC-801 | E I U |
| FR-002 | Object groups and inheritance | MVP | TC-218, TC-401 | I U |
| FR-003 | Billing-period rule | MVP | TC-150, TC-151, TC-152, TC-153 | U |
| FR-004 | Bulk object import | MVP | TC-402 | I |
| FR-010 | Upload | MVP | TC-403, TC-425 | I |
| FR-011 | Adapter registry and sniffing | MVP | TC-027, TC-911 | N U |
| FR-012 | Text decoding | MVP | TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-712 | R U |
| FR-013 | Dialect detection | MVP | TC-007, TC-008, TC-009, TC-605, TC-713 | P R U |
| FR-014 | Date and time parsing | MVP | TC-010, TC-011, TC-012, TC-013, TC-014, TC-015, TC-016, TC-161, TC-711 | R U |
| FR-015 | Metadata extraction | MVP | TC-017, TC-018, TC-719 | R U |
| FR-016 | Column to channel mapping | MVP | TC-019, TC-020, TC-021, TC-022, TC-026, TC-507, TC-709, TC-710 | G R U |
| FR-017 | Auto-matching | MVP | TC-128, TC-129, TC-404, TC-405, TC-802 | E I U |
| FR-018 | Declarative adapter descriptors | MVP | TC-028, TC-911 | N U |
| FR-019 | Elf daily-archive adapter | MVP | TC-500, TC-720 | G R |
| FR-020 | Canonical record store | MVP | TC-406, TC-603 | I P |
| FR-021 | Duplicates and conflicts | MVP | TC-100, TC-101, TC-718 | R U |
| FR-022 | Period computation | MVP | TC-150, TC-154 | U |
| FR-023 | Trimming | MVP | TC-114, TC-606 | P U |
| FR-024 | Overlap with existing reports | MVP | TC-115, TC-116, TC-408, TC-504 | G I U |
| FR-025 | Gaps | MVP | TC-112, TC-717 | R U |
| FR-026 | Incomplete periods | MVP | TC-113, TC-505 | G U |
| FR-027 | Mid-month split | MVP | TC-154, TC-412, TC-604 | I P U |
| FR-028 | Report label and sheet naming | MVP | TC-153, TC-155, TC-322 | U |
| FR-030 | Chained opening values | MVP | TC-156, TC-503, TC-600 | G P U |
| FR-031 | Opening override with audit | MVP | TC-119, TC-157, TC-413, TC-807 | E I U |
| FR-032 | Reset and replacement events | MVP | TC-120, TC-158, TC-503 | G U |
| FR-033 | Carry-over rounding policy | MVP | TC-159, TC-503 | G U |
| FR-034 | Chain seeding | MVP | TC-160 | I |
| FR-040 | Template upload | MVP | TC-215, TC-421 | I U |
| FR-041 | Region detection | MVP | TC-200, TC-201, TC-202, TC-203, TC-204, TC-205, TC-206, TC-207, TC-208, TC-216 | U |
| FR-042 | Binding proposals with confidence | MVP | TC-209, TC-501 | G U |
| FR-043 | Formula semantics extraction and defect detection | MVP | TC-210, TC-211, TC-212, TC-213, TC-214 | U |
| FR-044 | Confirmation UI | MVP | TC-220, TC-803 | E U |
| FR-045 | Versioned profiles | MVP | TC-217, TC-218 | U |
| FR-046 | Profile test-run | MVP | TC-421, TC-502 | G I |
| FR-047 | Profile export and import | Later | TC-219 | U |
| FR-048 | Layout robustness of learning and rendering | MVP | TC-700, TC-701, TC-702, TC-703, TC-704, TC-705, TC-706, TC-707, TC-708, TC-721 | R |
| FR-050 | Workbook cloning and packaging | MVP | TC-313, TC-321, TC-423 | I U |
| FR-051 | Raw-zone injection | MVP | TC-309 | U |
| FR-052 | Row formula generation | MVP | TC-300, TC-301, TC-308 | U |
| FR-053 | Unused rows and overflow | MVP | TC-303, TC-304, TC-305, TC-704 | R U |
| FR-054 | Totals generation | MVP | TC-302, TC-315 | U |
| FR-055 | Summary block | MVP | TC-214, TC-306 | U |
| FR-056 | Title fields | MVP | TC-307 | U |
| FR-057 | Constant and not-measured fields | MVP | TC-308 | U |
| FR-058 | Recalculation and cached values | MVP | TC-317, TC-318, TC-506 | G I |
| FR-059 | Date and number formats | MVP | TC-310, TC-314 | U |
| FR-060 | Foreign region policy | MVP | TC-208, TC-311 | U |
| FR-061 | Deterministic output | MVP | TC-312, TC-602 | P U |
| FR-070 | Report lifecycle | MVP | TC-126, TC-408 | I U |
| FR-071 | Preview | MVP | TC-420, TC-804 | E I |
| FR-072 | Download | MVP | TC-410, TC-805 | E I |
| FR-073 | History | MVP | TC-409, TC-805 | E I |
| FR-074 | Batch generation | MVP | TC-411, TC-806, TC-908 | E I N |
| FR-075 | Batch upload summary | MVP | TC-404, TC-802 | E I |
| FR-076 | Stale cascade | MVP | TC-124, TC-408 | I U |
| FR-080 | Validation engine | MVP | TC-127, TC-418 | U U+I |
| FR-081 | Gating and acknowledgement | MVP | TC-126, TC-407 | I U |
| FR-082 | Severity configuration | MVP | TC-125 | U |
| FR-083 | Status-code dictionary | MVP | TC-106, TC-107, TC-422 | I U |
| FR-090 | Authentication and roles | MVP | TC-414, TC-800, TC-905 | E I N |
| FR-091 | API tokens | MVP | TC-415 | I |
| FR-092 | Audit log | MVP | TC-419 | I |
| FR-093 | Settings | MVP | TC-416 | I |
| FR-094 | Backup and restore | MVP | TC-417, TC-909 | I N |
| FR-095 | Internationalisation | MVP | TC-418, TC-808 | E U+I |
| FR-096 | Two-factor authentication | Later | TC-414 | I |
| FR-097 | PostgreSQL option | Later | TC-913 | N |
| NFR-001 | Single deployable | MVP | TC-900, TC-914 | N |
| NFR-002 | Performance | MVP | TC-901, TC-902 | N |
| NFR-003 | Numeric correctness | MVP | TC-316, TC-903 | N U |
| NFR-004 | Workbook fidelity and compatibility | MVP | TC-313, TC-506, TC-904 | G N U |
| NFR-005 | Security | MVP | TC-425, TC-426, TC-905 | I N |
| NFR-006 | Privacy in logs | MVP | TC-906 | N |
| NFR-007 | Observability | MVP | TC-907 | N |
| NFR-008 | Reliability | MVP | TC-908 | N |
| NFR-009 | Backup objectives | MVP | TC-909 | N |
| NFR-010 | Accessibility and UX | MVP | TC-910 | N |
| NFR-011 | Determinism | MVP | TC-602 | P |
| NFR-012 | Extensibility | MVP | TC-911 | N |
| NFR-013 | Browser support | MVP | TC-912 | N |
| NFR-014 | Fail loudly | MVP | TC-721, TC-915 | N R |
| NFR-015 | API contract conformance | MVP | TC-424, TC-913 | I N |
| VR-001 | ENCODING_UNDETECTED | B | TC-005 | U |
| VR-002 | HEADER_NOT_FOUND | B | TC-029 | U |
| VR-003 | REQUIRED_CHANNEL_MISSING | B | TC-022, TC-715 | R U |
| VR-004 | DATE_UNPARSEABLE | B | TC-011 | U |
| VR-005 | DATE_FORMAT_AMBIGUOUS | B | TC-013, TC-014 | U |
| VR-006 | NUMBER_UNPARSEABLE | B | TC-023, TC-024 | U |
| VR-007 | SERIAL_NOT_FOUND | W | TC-018, TC-719 | R U |
| VR-008 | OBJECT_NOT_MATCHED | W | TC-129, TC-404 | I U |
| VR-009 | SERIAL_MISMATCH | B | TC-128 | U |
| VR-010 | UNKNOWN_COLUMN | W | TC-021, TC-716 | R U |
| VR-011 | TIMESTAMP_NOT_ALIGNED | W if | TC-015, TC-016 | U |
| VR-012 | EMPTY_ROWS_IGNORED | I | TC-025, TC-714 | R U |
| VR-013 | ROW_MALFORMED | B | TC-030 | U |
| VR-020 | DUPLICATE_IDENTICAL | I | TC-100, TC-718 | R U |
| VR-021 | DUPLICATE_CONFLICT | B | TC-101 | U |
| VR-022 | UPTIME_OUT_OF_RANGE | B | TC-102, TC-103 | U |
| VR-023 | NEGATIVE_QUANTITY | B | TC-104 | U |
| VR-024 | NEGATIVE_DT | W | TC-105 | U |
| VR-025 | UNKNOWN_STATUS_CODE | W | TC-106, TC-422 | I U |
| VR-026 | NON_OK_STATUS | W | TC-107 | U |
| VR-027 | STATUS_UPTIME_INCONSISTENT | W | TC-108 | U |
| VR-028 | SUPPLY_RETURN_IMBALANCE | W | TC-109 | U |
| VR-029 | OUTLIER | W | TC-110 | U |
| VR-030 | TEMPERATURE_OUT_OF_RANGE | W | TC-111 | U |
| VR-040 | MISSING_DAYS | B (W with `gaps.policy=render_blank`) | TC-112, TC-717 | R U |
| VR-041 | PERIOD_INCOMPLETE | W for draft, B at finalisation | TC-113, TC-505 | G U |
| VR-042 | RECORDS_OUTSIDE_PERIOD | I | TC-114 | U |
| VR-043 | OVERLAP_IDENTICAL | I | TC-115, TC-504 | G U |
| VR-044 | OVERLAP_CONFLICT | B | TC-116, TC-504 | G U |
| VR-045 | CHAIN_DISCONTINUITY | B | TC-117, TC-503 | G U |
| VR-046 | COUNTER_NOT_MONOTONIC | B | TC-118, TC-607 | P U |
| VR-047 | OVERRIDE_WITHOUT_REASON | B | TC-119 | U |
| VR-048 | DEVICE_CHANGED_WITHOUT_EVENT | B | TC-120 | U |
| VR-049 | REPORTING_GAP | W | TC-121 | U |
| VR-050 | LABEL_PERIOD_MISMATCH | B | TC-122 | U |
| VR-051 | CAPACITY_EXCEEDED | I | TC-304 | U |
| VR-052 | REQUIRED_TEMPLATE_FIELD_EMPTY | W | TC-123 | U |
| VR-053 | PREDECESSOR_STALE | B | TC-124 | U |
| VR-060 | BINDING_UNCONFIRMED | B | TC-220 | U |
| VR-061 | BROKEN_FORMULA_REFERENCE | W at learning (fix proposed) | TC-211 | U |
| VR-062 | INCONSISTENT_TOTAL_RANGES | W (auto-fixed) | TC-212 | U |
| VR-063 | NESTED_AGGREGATE | W (auto-fixed) | TC-213 | U |
| VR-064 | FOREIGN_REGION | W | TC-208 | U |
| VR-065 | STALE_TEMPLATE_VALUES | W | TC-214 | U |
| VR-066 | TEMPLATE_UNSAFE | B | TC-215, TC-425 | I U |
| VR-067 | REGION_NOT_FOUND | B | TC-216, TC-703 | R U |
| VR-070 | RECALC_UNAVAILABLE | W (B when `recalc.required=true` at finalisation) | TC-318 | I |
| VR-071 | RECALC_MISMATCH | B | TC-319, TC-601 | I P |
| VR-072 | TOTALS_RANGE_INVALID | B | TC-315 | U |
| VR-073 | OUTPUT_STRUCTURE_MISMATCH | B | TC-313 | U |
| VR-074 | TEXT_DATE_IN_OUTPUT | B | TC-314 | U |
| VR-075 | FORMULA_ERROR_VALUE | B | TC-320 | I |
<!-- MATRIX:END -->

## 0.1 Goals

| ID | Goal | Measured by |
|---|---|---|
| G-1 | Produce a finished monthly report for an object from its raw export in < 2 minutes of operator time | E2E TC-804 timing; batch NFR-002 |
| G-2 | Never produce a final report with numbers that disagree with the source data | NFR-014, VR-071, the robustness suite |
| G-3 | Support new device exports and new report layouts without code changes | NFR-012, TC-911 |
| G-4 | Keep an auditable counter chain across reports, device replacements and resets | FR-030…034, FR-092 |
| G-5 | Handle hundreds to thousands of objects per month | FR-074, NFR-002 |

## 0.2 Scope

**In scope (MVP).** Registry; upload and auto-match; descriptor adapters (Эльф first); canonical store; validation; periods, splits and overlaps; counter chain and events; template learning with confirmation; versioned profiles; generation; LibreOffice reconciliation; preview, download, history, regeneration and batches; auth, roles, tokens, audit, settings, i18n (ru/en), backup and restore; Docker and systemd delivery.

**Non-goals.**

* Reading devices directly (Modbus/M-Bus/GSM).
* Electronic submission to the heat supplier and e-signatures.
* Editing spreadsheets in the browser.
* Encoding Методика №99/пр calculations, which needs a domain owner decision (AQ-10).
* BI dashboards and multi-tenant SaaS.
* PDF export (Later candidate).

**Later phase.** FR-047 (profile import UI), FR-096 (TOTP), FR-097 (PostgreSQL), a descriptor editor UI, a Windows build, more adapters, PDF export, and a rule pack for abnormal-situation calculations once AQ-06/07/10 are answered.

## 0.3 Glossary

The domain glossary is in 02 §2.2. Spec-specific terms:

| Term | Meaning |
|---|---|
| FR / NFR / VR / TC / AC | Functional req. / non-functional req. / validation rule / test case / acceptance criterion |
| INC | An inconsistency found in the example files (01 §1.9) |
| AQ / R | Assumption or open question / risk (09) |
| INV | Domain invariant (02 §2.6) |
| ADR | Architecture decision record (03 §3.2) |
| SL | Implementation slice (08) |
| Anchor | A semantic locator (label + synonyms + unit + relative offset) resolved to a cell at run time |
| Capacity | The number of data rows available in a template's daily table |
| Oracle | An independently computed expected result used by tests |
| Fixture | Test input data. Real-data fixtures live only in `testdata/fixtures/real/` |

## 0.4 Document map

| Doc | Content |
|---|---|
| 01-findings | Phase 0: evidence from the two files, plus 23 inconsistencies with resolutions |
| 02-domain-model | Phase 1: contexts, glossary, channels, entities, lifecycle, invariants |
| 03-architecture | Phase 2: 3x-ui analysis, ADRs, pipeline, learning and rendering rules, packages, build, config, security, observability, deployment |
| 04-requirements | Phase 3: FR and NFR with Given/When/Then and tests |
| 05-validation-rules | VR catalogue with severities and messages; reconciliation procedure |
| 06-api-and-data-model | REST contract, error model, tables and indexes, profile and adapter schemas |
| 07-test-strategy-and-traceability | Phase 4: pyramid, catalogue, robustness suite, fixtures, full matrix |
| 08-tdd-implementation-plan | Phase 5: 22 red-green-refactor slices |
| 09-assumptions-and-open-questions | AQ register and risks |

## 0.5 Self-review against the guardrails (Phase 6)

| Check | Method | Result |
|---|---|---|
| Every requirement has acceptance criteria and a test ID | `check_spec.py` checks 1–2 | Pass after fixes. The first run found 14 gaps: 13 catalogued tests not linked to a requirement and 1 inconsistency resolution with no FR/VR. Fixed by adding FR-048 (layout robustness), NFR-015 (API contract) and AC-014.4, linking TC-605/709/712/607, and completing INC-13. |
| Every test is planned before implementation, in exactly one slice | Check 4; each slice lists Red before Green | Pass |
| Every identified inconsistency has a defined resolution | Check 5 over INC-01…INC-23 | Pass. Covers all 10 inconsistencies named in the brief plus 13 found in the analysis (INC-11…INC-23). |
| No requirement depends on a cell address | Check 6 (regex over 04 and 05) | Pass. Addresses appear only in 01 (evidence), in fixture descriptions and as informational `resolved_range` in the API. |
| The Эльф layout, the 23rd–22nd period, sheet naming and template addresses are not hard-coded in the core | Review of 03 and 06 | Pass. Эльф is a descriptor file. The period rule and naming pattern are settings or object configuration (shipped default: calendar month). Anchors are semantic. |
| Statements about the examples are grounded | Scripts in `_evidence/` reproduce every number in 01 | Pass |
| Real PII is kept out of code and logs | NFR-006, TC-906, fixture layout 07 §7.7 | Pass (phone redacted in 01) |
| No vague requirements | Review: every requirement has a numeric or enumerated criterion | Pass. Thresholds are explicit (for example 0.85/0.60 confidence, 59 s alignment, 2 % imbalance, 1e-9 tolerance). |
| Domain uncertainty is recorded, not guessed | 09 AQ-01…AQ-18 | Pass |

Rerun the check:

```bash
python3 -I spec/_evidence/check_spec.py --matrix
```
