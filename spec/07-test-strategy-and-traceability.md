# 07 — Test strategy and traceability (Phase 4)

## 7.1 Principles

* **Tests first.** Every slice in 08 starts with failing tests named by TC ID. A test's Go name or Vitest/Playwright title begins with its TC ID, for example `func TestTC150_PeriodRuleAnchor23(t *testing.T)`, so the traceability check can grep for it (§8).
* **Oracle independence.** Expected numbers in golden tests come from fixtures computed outside the production code (the scripts in `spec/_evidence/` and hand-checked values in 01). The reconciliation calculator never shares code with the formula renderer.
* **Fail loudly.** A robustness test passes only if the output numbers equal the oracle or the pipeline stops with the expected rule ID or error code. "Some output was produced" is never a pass.
* **No real PII outside `testdata/fixtures/real/`.** Synthetic fixtures use made-up names (`ООО «Тест-Сервис»`, `ул. Примерная, 1`, serial `10000001`).

## 7.2 Test pyramid

```mermaid
flowchart TB
  E2E["E2E UI (Playwright) ~10 flows"]
  INT["Integration (Go httptest + SQLite temp + LibreOffice when present) ~30"]
  GOLD["Golden-file (real fixtures) ~8"]
  PROP["Property-based (rapid) ~8"]
  ROB["Layout-robustness (mutations) ~22"]
  UNIT["Unit (Go testing, Vitest) ~130"]
  E2E --- INT --- GOLD --- PROP --- ROB --- UNIT
```

| Level | Tooling | Runs | Budget |
|---|---|---|---|
| Unit | `go test ./...` (stdlib `testing`, `testify/require`), Vitest + Vue Test Utils | every commit | < 60 s |
| Property | `pgregory.net/rapid` (100 runs per property in CI, 10 000 nightly) | every commit / nightly | < 60 s / < 20 min |
| Golden | Go tests reading `testdata/fixtures/real/*` and `testdata/golden/*` | every commit | < 30 s |
| Robustness | Go tests generating mutated fixtures in a temp dir (§6) | every commit | < 90 s |
| Integration | Go `httptest` server, temp data dir, LibreOffice when installed (CI image has it) | every commit | < 5 min |
| E2E | Playwright (Chromium; Firefox nightly), against the built binary | every PR | < 10 min |
| Perf / NFR | Go benchmarks + k6-like Go load driver, nightly on a reference runner | nightly | — |

Coverage gates (TC-913): `internal/{textio,canonical,adapter,validate,period,chain,template,xlsx,reconcile}` ≥ 90 % statements; everything else ≥ 70 %; frontend ≥ 70 % lines. `go vet`, `staticcheck`, `vue-tsc`, ESLint and the import-layering test must pass.

## 7.3 Test catalogue

Level: U unit, P property, G golden, R robustness, I integration, E end-to-end, N non-functional. The Given/When/Then of each requirement in 04 is the acceptance oracle. The "Checks" column states the concrete assertion.

### 7.3.1 Text and adapters (TC-001…TC-030)

| ID | Lvl | Checks | Fixture |
|---|---|---|---|
| TC-001 | U | UTF-8 BOM stripped; first header `Дата` | FX-CSV-ELF-1 |
| TC-002 | U | UTF-8 without BOM decodes identically | gen: strip BOM |
| TC-003 | U | cp1251 decodes identically; encoding reported `windows-1251` | gen: re-encode |
| TC-004 | U | UTF-16LE with BOM decodes identically | gen |
| TC-005 | U | random bytes → VR-001 | gen |
| TC-006 | U | CRLF, LF, CR and mixed line endings → 36 lines | gen |
| TC-007 | U | delimiter detection `, ; \t \|` | gen |
| TC-008 | U | `;` + decimal comma → 2.88; `,` + decimal point → 2.88 | gen |
| TC-009 | U | quoted field containing the delimiter and `""` | gen |
| TC-010 | U | `10/20/2026 0:00` → 2026-10-20T00:00 | inline |
| TC-011 | U | `24.09.2025 0:00:00` parsed; `32.13.2025` → VR-004 | inline |
| TC-012 | U | Excel serial 46315 and native datetime parsed (xlsx input) | gen xlsx |
| TC-013 | U | stamps 01/02…12/02 parseable as D/M and M/D, both daily → VR-005 | gen |
| TC-014 | U | FX-CSV-ELF-1 stamps: only M/D yields a daily sequence → chosen | FX-CSV-ELF-1 |
| TC-015 | U | 00:00:01 → aligned, VR-011 warning | inline |
| TC-016 | U | 13:00 → VR-011 blocking | inline |
| TC-017 | U | title → model `Эльф`, serial `19503113` | FX-CSV-ELF-1 |
| TC-018 | U | no title, no serial in the filename → VR-007 | gen |
| TC-019 | U | label normalisation: NFKC, case, ё, homoglyph fold, whitespace and newline; `Tпод_Тобр` (Latin T + Cyrillic Т) equals the dictionary code | inline |
| TC-020 | U | `_2` suffix → circuit 2 for status and uptime | FX-CSV-ELF-1 |
| TC-021 | U | unknown column `Foo` → VR-010, kept in `extra` | gen |
| TC-022 | U | missing `V1_обр` → VR-003 | gen |
| TC-023 | U | numbers `1 234,5`, NBSP, `−5`, `+3` | inline |
| TC-024 | U | `abc` in a numeric column → VR-006 with row and column | gen |
| TC-025 | U | trailing empty rows and `,,,,` rows → ignored, VR-012 | gen |
| TC-026 | U | `Vпод_min;Vобр_min;` → {VПОД_MIN, VОБР_MIN}; `Ok` → {} with class ok | inline |
| TC-027 | U | sniff: Elf ≥ 0.95; two close candidates → `needs_adapter_choice` | FX-CSV-ELF-1 + synthetic descriptor |
| TC-028 | U | descriptor schema: missing synonyms / unknown property → `adapter.schema_invalid` with JSON path | inline |
| TC-029 | U | no header row → VR-002 | gen |
| TC-030 | U | row with 9 fields of 11 → VR-013 | gen |

### 7.3.2 Validation (TC-100…TC-129)

| ID | Lvl | Checks |
|---|---|---|
| TC-100 | U | identical duplicate → one record, VR-020 |
| TC-101 | U | conflicting duplicate → VR-021 with both values; report generation blocked |
| TC-102 | U | uptime 24.5 → VR-022 |
| TC-103 | U | uptime −1 → VR-022 |
| TC-104 | U | V1 −0.1 → VR-023 |
| TC-105 | U | t1 < t2 → VR-024 |
| TC-106 | U | token `XYZ_fault` not in the dictionary → VR-025; adding it to the dictionary clears it |
| TC-107 | U | 06.26 reproduction → VR-026 lists 8 days with codes and the treatment `include` |
| TC-108 | U | synthetic: status Ok with uptime 23.5 → VR-027; status `VПОД_MIN` with uptime 24 → VR-027; status `TПОД_ТОБР` with 23.98 → no fire |
| TC-109 | U | V1 = 100, V2 = 95 → 5 % > 2 % → VR-028; uptime 0 → no fire |
| TC-110 | U | one day 10× median → VR-029 |
| TC-111 | U | t1 = 160 → VR-030 |
| TC-112 | U | missing 05.11 → VR-040 naming the date; policy `render_blank` → W |
| TC-113 | U | data to 22.11 for a period ending 23.11 → VR-041 W at draft, B at finalize |
| TC-114 | U | CSV vs 11.26 → VR-042 count 4 (20.10–23.10) |
| TC-115 | U | overlap equal → VR-043, records excluded |
| TC-116 | U | overlap differing → VR-044 with diffs |
| TC-117 | U | opening 1 ≠ previous closing 2 → VR-045; with an event → clear |
| TC-118 | U | negative Σ forced via override → VR-046 |
| TC-119 | U | override reason `ok` (< 5 chars) → VR-047 |
| TC-120 | U | serial change without an event → VR-048 |
| TC-121 | U | 03.26 → 06.26 → VR-049 naming 04.26–05.26 |
| TC-122 | U | label `10.26` for a period ending in November → VR-050 |
| TC-123 | U | empty contract number → VR-052 |
| TC-124 | U | predecessor finalised v2 with a different closing → VR-053 |
| TC-125 | U | severity override allowed for VR-028; refused for VR-071 (`validation.severity_locked`) |
| TC-126 | U | finalize gate: blocking → 409 `report.blocking_results`; unacknowledged warning → 409; all acknowledged → Final |
| TC-127 | U | catalogue meta-test: every VR-xxx in 05 exists in `catalog.json` with severity, scope, ru and en messages, and a test |
| TC-128 | U | file serial ≠ object serial → VR-009 |
| TC-129 | U | unknown serial → VR-008, file in the inbox |

### 7.3.3 Period and chain (TC-150…TC-161)

| ID | Lvl | Checks |
|---|---|---|
| TC-150 | U | rule {23, interval_end, end_month}, 2026-11 → 31 stamps 24.10…23.11, display start 23.10.2026 |
| TC-151 | U | rule {1, interval_end}, 2028-02 → 29 stamps |
| TC-152 | U | anchor `last` for February 2027 and 2028; anchor 29 → schema error |
| TC-153 | U | label `{MM}.{YY}` with end_month → `11.26`; start_month variant |
| TC-154 | U | split at 05.10 → `10.26` (24.09–05.10, 12 stamps) and `10.26 2` (06.10–23.10, 18 stamps) |
| TC-155 | U | custom naming pattern `{YYYY}-{MM}#{seq}` |
| TC-156 | U | opening = previous closing (decimal exact) |
| TC-157 | U | override stored as an event with author and reason; audit row |
| TC-158 | U | reset event supplies new openings; VR-045 clears |
| TC-159 | U | Тш carry 27 346.98 → 27 347 (0 decimals, half_up); М1 exact |
| TC-160 | I | seed from `10.26 2` → closings 35 583.9 / 35 560.82 / 194.41 / 3 602 |
| TC-161 | U | stamps on a DST change date stay naive local (no shift) |

### 7.3.4 Template learning and profiles (TC-200…TC-220)

| ID | Lvl | Checks |
|---|---|---|
| TC-200 | U | normalisation of `Погрешность\nрасходомеров` → `погрешность расходомеров`; unit split `V1, м3` |
| TC-201 | U | daily header found on all 13 example sheets and on the legacy `06.21` sheet |
| TC-202 | U | totals row found by `ИТОГО:`; `Всего` synonym (synthetic) |
| TC-203 | U | raw zone of 11 columns matched to `elf-daily-csv` at ratio 1.0; legacy 7-column set matched at ≥ 0.7 |
| TC-204 | U | summary: start/end/difference rows; 4 counters М1, М2, Q, Тш with source columns |
| TC-205 | U | title: month `октябрь`, year `2026 г.`, contract label with empty value |
| TC-206 | U | signature block detected by keywords; static |
| TC-207 | U | settings table detected; static |
| TC-208 | U | foreign 2022 cluster → VR-064, default policy `clear` |
| TC-209 | U | confidence: date/V1/V2/М1/М2/imbalance/t1/t2/dt/Qот/Тш ≥ 0.85; constants 0.60–0.85; scoring formula weights asserted on crafted inputs |
| TC-210 | U | expression extraction: imbalance = col(v1) − col(v2); dt = col(t1) − col(t2) |
| TC-211 | U | V3 column → raw ref to an empty column → VR-061, fix `constant 0` |
| TC-212 | U | totals ranges differ → VR-062 |
| TC-213 | U | AVERAGE(SUM()) → VR-063, fix SUM |
| TC-214 | U | stale start dates on `08.26` and `12.25` → VR-065; generated start dates are computed |
| TC-215 | U | `.xlsm` / `vbaProject.bin` / external link → VR-066 |
| TC-216 | U | sheet without totals → VR-067 `totals` |
| TC-217 | U | activation creates v(n+1) with a sha256; the stored version JSON is immutable (update → error) |
| TC-218 | U | profile resolution object > group > default |
| TC-219 | U | profile JSON Schema: rejects A1 addresses in anchors; export → import round trip with an equal hash |
| TC-220 | U | activation blocked while any VR-060 is open |

### 7.3.5 Formula builder and generator (TC-300…TC-322)

| ID | Lvl | Checks |
|---|---|---|
| TC-300 | U | AST → A1 rendering with column letters resolved at runtime; refs beyond Z (AA, AB) |
| TC-301 | U | per-row expressions for 18 rows render `=I15-J15` … only as a consequence of the resolved positions (the assertion compares with positions computed from the template, not literals) |
| TC-302 | U | totals SUM/AVERAGE over exactly the first..last data rows |
| TC-303 | U | 6 records, capacity 34 → cleared rows; evaluated AVERAGE = mean of 6 |
| TC-304 | U | 40 records, capacity 34 → 6 rows inserted; merges and styles copied; totals and signature shifted; VR-051 |
| TC-305 | U | cleared rows keep their style ids and merges |
| TC-306 | U | summary closing = opening + total; difference formula; start/end dates |
| TC-307 | U | month name nominative ru for 1..12; `2026 г.` |
| TC-308 | U | constant bindings rendered; preview "not measured" flag |
| TC-309 | U | raw zone written typed (numeric dates, decimals as numbers, status text) |
| TC-310 | U | date number format `dd.mm.yyyy` applied |
| TC-311 | U | foreign region cleared (values) and kept (policy keep) |
| TC-312 | U | same inputs twice → equal content hash |
| TC-313 | U | structural diff: merges, widths, heights and page setup equal the template outside bound cells; inserting rows is an allowed change |
| TC-314 | U | no text in date-bound cells → VR-074 passes; injected text → VR-074 fires |
| TC-315 | U | self-check detects a tampered range → VR-072 |
| TC-316 | U | independent calculator over the `10.25` fixture → ΣV1 2 251.5, avg t1 72.17 (2 dp) |
| TC-317 | I | LibreOffice runner converts and returns cached values; timeout kills the process group |
| TC-318 | I | `YP_SOFFICE=off` → fallback evaluator, VR-070; with recalc.required finalize is blocked |
| TC-319 | I | tampered workbook (one total edited) → VR-071 names the cell role |
| TC-320 | I | a formula producing `#DIV/0!` → VR-075 |
| TC-321 | U | journal workbook: 13 sheets in chronological order, each from its own profile version |
| TC-322 | U | sheet-name sanitisation, length ≤ 31, uniqueness suffix |

### 7.3.6 Integration and API (TC-400…TC-426)

| ID | Lvl | Checks |
|---|---|---|
| TC-400 | I | objects CRUD; 409 on a duplicate code; problem+json shape |
| TC-401 | I | groups and inheritance via API |
| TC-402 | I | bulk import all-or-nothing with row errors |
| TC-403 | I | multi-file + zip upload; duplicate bytes → `duplicate: true` |
| TC-404 | I | auto-match; inbox; manual assign |
| TC-405 | I | two objects with the same active serial → `object.serial_ambiguous` |
| TC-406 | I | pipeline CSV → draft report with results stored; record set order-independent |
| TC-407 | I | acknowledge + finalize flow over HTTP |
| TC-408 | I | regenerate a Final → v2 Draft; v1 unchanged; finalising v2 supersedes v1 and marks successors stale |
| TC-409 | I | history endpoint lists versions with hashes and the profile version |
| TC-410 | I | download single (Final, `_DRAFT`) and batch zip with `summary.csv` |
| TC-411 | I | batch of 50 (1 blocking) → `completed_with_issues`, counts correct |
| TC-412 | I | split event via API → two periods and reports |
| TC-413 | I | override via API → event + audit + no VR-045 |
| TC-414 | I | role matrix: every endpoint × role → expected 2xx/403 |
| TC-415 | I | token scopes enforced; expired token → 401 |
| TC-416 | I | settings precedence; env-pinned → 409 `settings.env_pinned` |
| TC-417 | I | backup → wipe → restore → reports downloadable, content hashes equal |
| TC-418 | U+I | every message key exists in ru-RU and en-US; Accept-Language selects the locale |
| TC-419 | I | every mutating endpoint writes exactly one audit row |
| TC-420 | I | preview numbers = independent calculation for the fixture |
| TC-421 | I | template upload → learn → confirm → test-run → activate |
| TC-422 | I | status-code CRUD affects VR-025 on revalidation |
| TC-423 | I | object journal download |
| TC-424 | I | every response in the integration suite validates against `api/openapi.yaml` |
| TC-425 | I | upload limits (413), zip bomb (ratio, entries), path traversal, `.xlsm` → 415 + VR-066 |
| TC-426 | I | cookie flags (HttpOnly, SameSite=Strict, Secure behind https); missing CSRF token → 403 |

### 7.3.7 Golden-file tests (TC-500…TC-507)

| ID | Checks | Expected source |
|---|---|---|
| TC-500 | FX-CSV-ELF-1 → canonical JSON equals `testdata/golden/elf-19503113.canonical.json` (34 records, decimal strings) | Generated once by the independent Python script `testdata/tools/csv_to_canonical.py`, reviewed by hand |
| TC-501 | Learn the `10.26 2` sheet → `LearnResult` equals `testdata/golden/profile-elf-journal.learn.json` (regions, bindings, confidence bands, findings VR-061/062/063/064 and VR-065 when the sample is `08.26`) | Reviewed snapshot |
| TC-502 | For each of the 13 example sheets: regenerate from the sheet's own raw zone + its start values → ΣЕ, ΣК, ΣL, ΣT equal the cached sums exactly; averages equal the data-only averages of 01 §1.5; dates computed | 01 §1.4–1.5 |
| TC-503 | Chain over the 13 sheets with the fixture profile (Тш carry 0 dp): every transition passes except 03.26 → 06.26 (VR-045 ×4) and 06.26 → 07.26 (VR-045 ×3 for М1/М2/Q, since that rounding was ad hoc). With the fixture events file (reset at 06.26; override at 07.26 with reason "rounded in source journal") the chain is valid | 01 §1.4 |
| TC-504 | Seed `10.26 2` + ingest CSV → VR-043 (20.10, 21.10), VR-044 (22.10, 23.10); after regeneration closings = 35 535.1 / 35 514.72 / 194.31 / 3 602 | 01 §1.6 |
| TC-505 | CSV → 11.26 draft: 30 rows; ΣQ 89.52, ΣV1 6 039.4, ΣV2 5 981.7, ΣНаработка 719.88, avg t1 77.4943, avg t2 58.0153; VR-041 | 01 §1.6 |
| TC-506 | TC-505 output opened by LibreOffice and openpyxl `data_only`: cached totals equal the golden numbers; no repair; no error values | 01 §1.6 |
| TC-507 | Legacy sheet `06.21` (repo workbook) learned: raw zone with `tраб, V1, V2, T1, T2, Td, Q1`; imbalance expression = col(М1) − col(М2) as in its formulas; regenerated sums equal cached sums | 01 §1.8 |

### 7.3.8 Property-based tests (TC-600…TC-607), rapid generators

Generators: random daily series (length 1..62, values decimal with ≤ 3 dp in realistic ranges, statuses from the dictionary plus random tokens), random period rules, random capacity 10..40, random column orders.

| ID | Property |
|---|---|
| TC-600 | Continuity: for random chains of k reports, opening(i+1) = carry(closing(i)) unless an event exists (INV-02) |
| TC-601 | Sum and average consistency: evaluator(generated workbook) = independent calculation for every total, for any n vs capacity (INV-05, INV-06) |
| TC-602 | Idempotent regeneration: generate(x) twice → equal content hash (INV-07) |
| TC-603 | Order independence: shuffled rows and file order → equal canonical set and equal report hash (INV-08) |
| TC-604 | Split additivity: for any split stamp, Σ parts = Σ whole and the final closings are equal (INV-09) |
| TC-605 | Parse round trip: canonical → serialise in a random dialect (encoding, delimiter, decimal, date format, BOM, EOL) → parse → equal canonical |
| TC-606 | Trimming isolation: adding records outside the period never changes the report |
| TC-607 | Monotonic counters: non-negative inputs → closing ≥ opening (INV-04) |

## 7.4 Layout-robustness suite (TC-700…TC-721)

Implemented as table-driven tests. Each mutation is applied programmatically by `testdata/tools/mutate` (a Go package using excelize for templates and text transforms for exports) to the real fixtures. The **oracle** is the independent calculator's output for the unmutated input. Pass criterion for each row: *either* the report numbers equal the oracle (and the structure check passes), *or* the pipeline stops with exactly the listed error.

| ID | Mutation | Expected |
|---|---|---|
| TC-700 | Template: insert 2 empty columns before the daily table | Correct report |
| TC-701 | Template: swap the t1 and t2 display columns (headers move with them) | Correct report (bindings follow labels) |
| TC-702 | Template: rename headers to synonyms (`Сутки`→`Дата`, `Тш,ч`→`Тш, час`) | Correct report |
| TC-703 | Template: rename the `ИТОГО:` label to `Примечание` | Fails: VR-067 `totals` |
| TC-704 | Template: capacity 20 (delete rows) and capacity 40 (insert rows) | Correct report (rows inserted for n > 20) |
| TC-705 | Template: unmerge the date cells; merge date over 3 columns | Correct report; VR-073 passes (merges as in the mutated template) |
| TC-706 | Template: remove the raw zone | Correct report with `ref_mode=value` (values instead of raw refs) |
| TC-707 | Template: totals label `Всего:` and moved 2 rows lower | Correct report |
| TC-708 | Template: summary block moved below the signature | Correct report |
| TC-709 | Input: columns reordered randomly | Correct report |
| TC-710 | Input: headers renamed to synonyms (`Q1 под`, `tраб`, `V2`) | Correct report |
| TC-711 | Input: date format `dd.MM.yyyy`, ISO, Excel serial (xlsx) | Correct report |
| TC-712 | Input: cp1251; UTF-16LE BOM | Correct report |
| TC-713 | Input: `;` delimiter + decimal comma | Correct report |
| TC-714 | Input: empty trailing rows and trailing delimiters | Correct report; VR-012 |
| TC-715 | Input: `V1_обр` column removed | Fails: VR-003 |
| TC-716 | Input: extra column `Comment` | Correct report; VR-010 |
| TC-717 | Input: one day removed | Fails finalisation: VR-040 |
| TC-718 | Input: one row duplicated / duplicated with a changed value | Correct report + VR-020 / fails with VR-021 |
| TC-719 | Input: title line removed, serial in the filename | Correct report; source `filename` |
| TC-720 | Input: same data exported as `.xlsx` | Correct report, equal canonical |
| TC-721 | Meta: run every template mutation × every input mutation (cartesian, 9 × 12) and assert that no combination yields numbers ≠ oracle without a blocking error | All combinations pass |

## 7.5 End-to-end UI tests (TC-800…TC-808), Playwright against the built binary with a temp data dir

| ID | Flow |
|---|---|
| TC-800 | First-run setup → admin login → logout; a viewer sees no edit buttons |
| TC-801 | Create an organisation, a group and an object with a device; validation messages for empty fields |
| TC-802 | Drop a zip (CSV for a known serial plus one unknown) → summary table → inbox → assign |
| TC-803 | Template wizard: upload the example → regions overlay visible → amber bindings must be confirmed → test-run diff → activate |
| TC-804 | Generate 11.26 → preview → validation panel (VR-041 visible) → the finalize button is disabled with an explanation |
| TC-805 | Download a draft (`_DRAFT`), regenerate, history shows 2 versions, stale banner on the successor |
| TC-806 | Batch for a group of 5 → progress → result counts → zip download |
| TC-807 | Opening override with a reason; device replacement event; preview shows the markers |
| TC-808 | Switch ru/en; dates `23.10.2026` and numbers `1 234,56` in ru |

## 7.6 Non-functional tests (TC-900…TC-915)

| ID | Checks |
|---|---|
| TC-900 | `go build` output serves `/` (SPA index), `/assets/*` and `/api/v1/healthz`; the binary does not read `frontend/` at runtime |
| TC-901 | Benchmarks: parse 400 rows ≤ 200 ms p95; render ≤ 800 ms p95 |
| TC-902 | Load: 1 000 synthetic objects batch ≤ 30 min, RSS ≤ 1.5 GB (nightly) |
| TC-903 | Decimal: Σ of 10 000 random 3-dp values equals the integer-scaled sum; no float in core packages (lint: forbid `float64` in `canonical`, `chain`, `reconcile`) |
| TC-904 | OOXML schema validation of outputs; LibreOffice opens with no repair; manual Excel checklist per release (documented in `docs/release-checklist.md`) |
| TC-905 | bcrypt cost 12; login rate limit; security headers present |
| TC-906 | PII scan: logs and metrics after the E2E run contain none of the fixture PII strings (list in `testdata/fixtures/real/PII.txt`) |
| TC-907 | `/metrics` exposes the names in 03 §3.10; `/readyz` 503 when the blob dir is read-only |
| TC-908 | kill -9 mid-batch → restart → resumes; no duplicated report versions |
| TC-909 | Backup and restore timing on 10 GB synthetic data ≤ 15 min |
| TC-910 | axe-core scan of the main pages: 0 serious or critical |
| TC-911 | Add the descriptor `testdata/adapters/testmeter.json` + a synthetic CSV → parsed with no code change; a new profile for a synthetic template → report |
| TC-912 | Smoke on Chrome, Firefox, Edge (Chromium) |
| TC-913 | CI gates: coverage thresholds, lint, import layering, OpenAPI client regenerated with no diff; Later: Postgres matrix (FR-097) |
| TC-914 | Docker image builds; container healthy within 30 s; `systemd-analyze verify` on the unit |
| TC-915 | Fail-loud gate: no Final and no non-`_DRAFT` download while VR-071 or any blocking result is open |

## 7.7 Fixtures and how to create them

```
testdata/
  fixtures/
    real/                      # REAL DATA — only here. Contains PII.txt listing strings that must never leak.
      elf-19503113/one_input_example1.csv            (FX-CSV-ELF-1, copied unchanged; sha256 recorded in MANIFEST)
      elf-19503113/finished_journal_reports_example.xlsx (FX-XLSX-JRN-1)
      legacy/input_report.xlsx                        (FX-XLSX-LEGACY, from .github/ai/)
      elf-19503113/events.json                        (reset at 06.26, override at 07.26 for TC-503)
    synthetic/                 # Generated, PII-free, committed for review
      objects_500.csv, testmeter.csv, template_minimal.xlsx, ...
  golden/                      # Expected outputs (JSON); regenerate only via `make golden` + review
  adapters/testmeter.json
  tools/
    csv_to_canonical.py        # independent oracle for TC-500 (Python stdlib only)
    sheet_oracle.py            # computes sums/averages/chains from raw zones (from spec/_evidence)
    mutate/                    # Go: template and input mutators for §7.4
    synth/                     # Go: synthetic series + objects generator (seeded)
```

* The real files are added to `testdata/fixtures/real/` with a `MANIFEST.sha256`. A pre-commit hook and a CI job (TC-906) fail if any string from `PII.txt` appears outside `testdata/fixtures/real/` and `spec/01-findings.md`.
* Golden JSON files are produced by the **Python** oracles (not by the Go code under test) and are reviewed by a person once. `make golden-check` fails on any diff.
* Synthetic data comes from `go run ./testdata/tools/synth --seed 42`. The seed is fixed so the output is reproducible.
* Mutated fixtures are generated into `t.TempDir()` at test time and never committed.

## 7.8 Traceability rules and automated check

`spec/_evidence/check_spec.py` (run in CI on `spec/**`) verifies that:

1. every FR, NFR and VR has ≥ 1 TC;
2. every FR and NFR has ≥ 1 Given/When/Then;
3. every referenced TC is defined in this catalogue and every defined TC is referenced by a requirement or rule;
4. every TC appears in exactly one slice of 08 under "Red";
5. every INC in 01 has a resolution that cites an FR or VR;
6. 04 and 05 contain no A1 cell addresses (tokens like `F9` or `AB15`; channel names such as V1, T2 and Q1 are allow-listed).

Once code exists, the same script greps the source tree for `TC\d{3}` names, so every catalogued test has an implementation.

## 7.9 Requirement-to-test traceability matrix

The matrix is generated by `check_spec.py --matrix` from 04 and 05. The full matrix is below.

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
