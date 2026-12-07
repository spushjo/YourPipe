# 04 — Functional and non-functional requirements (Phase 3)

Conventions:

* "MUST" means mandatory.
* Every requirement has a phase tag (**MVP** or **Later**), acceptance criteria in Given/When/Then form (AC-nnn.k) and the test IDs that cover it.
* Requirements never name cell addresses. Positions are always resolved from the template profile (ADR-04).
* Validation rules (VR-xxx) are specified in 05. Test cases (TC-xxx) are catalogued in 07.

## 4.1 Registry

### FR-001 Object registry — MVP
The system MUST store metering objects with: unique code, organization, address, contract number (optional), responsible person (optional), group (optional), device assignment(s), period rule (optional, inherited), template profile (optional, inherited), timezone, and active flag.
* AC-001.1 Given an admin or operator, When they create an object with a unique code and the required fields, Then it is stored, listed and audited.
* AC-001.2 Given an object code that already exists, When a create is attempted, Then the API returns 409 `object.code_conflict` and nothing is stored.
* AC-001.3 Given an object without a contract number, When a report is generated, Then VR-052 is raised as a warning and the title shows the contract label without a number.

**Tests:** TC-400, TC-123, TC-801

### FR-002 Object groups and inheritance — MVP
Objects MAY belong to one group. Period rule, template profile and validation severity overrides resolve in the order object → group → system default.
* AC-002.1 Given a group with profile P and an object without its own profile, When the effective profile is resolved, Then it is P.
* AC-002.2 Given that the object has its own profile Q, When it is resolved, Then it is Q.

**Tests:** TC-218, TC-401

### FR-003 Billing-period rule — MVP
A period rule MUST define `anchor_day` (1–28 or `last`), `stamp_semantics` (`interval_end` | `interval_start`), `label_rule` (`end_month` | `start_month`) and `allow_partial`. A single period MAY get a boundary override (start and/or end) with a mandatory reason. The override is audited.
* AC-003.1 Given the rule {anchor 23, interval_end, end_month}, When the periods for billing month 2026-11 are computed, Then the expected stamps are 2026-10-24 00:00 … 2026-11-23 00:00 (31 stamps) and the label is `11.26`.
* AC-003.2 Given {anchor 1, interval_end}, When computing February 2028, Then the stamps are 2028-02-02 … 2028-03-01 (29 stamps).
* AC-003.3 Given a boundary override without a reason, When it is saved, Then 422 `period.override_reason_required`.

**Tests:** TC-150, TC-151, TC-152, TC-153

### FR-004 Bulk object import — MVP
Admins MUST be able to import objects from a CSV (UTF-8 or cp1251, `;` or `,`) with the columns `code, organization, address, contract_number, device_model, device_serial, group, timezone`. The import is all-or-nothing, with a row-level error report.
* AC-004.1 Given a 500-row file with one invalid serial, When it is imported, Then nothing is stored and the response lists row 37 with `object.serial_invalid`.
* AC-004.2 Given a valid file, When it is imported, Then 500 objects and their device assignments exist.

**Tests:** TC-402

## 4.2 Ingestion

### FR-010 Upload — MVP
Users MUST be able to upload one or many files, or a zip, in one request. Every file is stored content-addressed (SHA-256). Re-uploading identical bytes MUST NOT create duplicate records; it returns the existing upload-file id and `duplicate: true`.
* AC-010.1 Given a zip with 3 CSVs, When it is uploaded, Then 3 upload-files are created, each with a detection result.
* AC-010.2 Given the same CSV uploaded twice, When the second upload completes, Then it reports `duplicate: true` and the record count is unchanged.

**Tests:** TC-403, TC-425

### FR-011 Adapter registry and sniffing — MVP
Every adapter (descriptor-based or code) exposes `Sniff` returning a score in [0, 1]. The best adapter with a score ≥ 0.8 that leads the next one by ≥ 0.1 is chosen automatically. Otherwise the file is marked `needs_adapter_choice` and the user selects an adapter.
* AC-011.1 Given FX-CSV-ELF-1, When it is sniffed, Then `elf-daily-csv` scores ≥ 0.95 and is chosen.
* AC-011.2 Given two adapters scoring 0.85 and 0.82, When sniffing, Then the status is `needs_adapter_choice` with both candidates listed.

**Tests:** TC-027, TC-911

### FR-012 Text decoding — MVP
The decoder MUST detect and strip BOMs (UTF-8, UTF-16 LE/BE). Without a BOM it MUST try strict UTF-8, then Windows-1251 (accepted only if ≥ 95 % of letters are Cyrillic or ASCII), and otherwise fail with VR-001. Line endings CRLF, LF and CR are all accepted.
* AC-012.1 Given FX-CSV-ELF-1 (UTF-8 BOM, CRLF), When it is decoded, Then the first header field is `Дата` with no BOM character and there are 36 lines.
* AC-012.2 Given the same content in cp1251 without a BOM, When it is decoded, Then the decoded text is identical.
* AC-012.3 Given random binary bytes, When they are decoded, Then VR-001 is raised.

**Tests:** TC-001, TC-002, TC-003, TC-004, TC-005, TC-006, TC-712

### FR-013 Dialect detection — MVP
The delimiter MUST be detected among `, ; \t |` by field-count consistency over the first 50 non-empty lines. The decimal separator is detected per file: if the delimiter is `,`, the decimal is `.`; otherwise the decimal is `,` when numeric-looking fields contain `\d,\d` and none contain `\d\.\d{1,2}\b` followed by a further separator. Quoted fields (RFC 4180) are supported. A descriptor MAY pin the dialect.
* AC-013.1 Given `;`-delimited data with `2,88`, When it is parsed, Then the value is 2.88.
* AC-013.2 Given FX-CSV-ELF-1, Then the delimiter is `,` and the decimal is `.`.

**Tests:** TC-007, TC-008, TC-009, TC-605, TC-713

### FR-014 Date and time parsing — MVP
Supported inputs: textual formats from the descriptor's list (default: `M/D/YYYY H:mm`, `D.M.YYYY H:mm[:ss]`, `YYYY-MM-DD[ T]HH:mm[:ss]`), Excel date serials and native xlsx datetimes. When several formats parse all rows, the format whose stamps form a strictly increasing sequence with a 1-day step is chosen. If more than one still qualifies, VR-005 blocks. A time component within ±59 s of midnight is normalised to 00:00 with VR-011 (warning). Any other time of day raises VR-011 (blocking).
* AC-014.1 Given `10/20/2026 0:00`, Then the stamp is 2026-10-20 00:00.
* AC-014.2 Given a column where every value parses as both D/M and M/D and both sequences are daily, Then VR-005 blocks.
* AC-014.3 Given a datetime of 2026-10-22 00:00:01, Then the stamp is 2026-10-22 00:00 and VR-011 is a warning.

**Tests:** TC-010, TC-011, TC-012, TC-013, TC-014, TC-015, TC-016, TC-161, TC-711
* AC-014.4 Given a record stamped 2026-03-29 00:00 in an object with a DST timezone, When it is stored and read back, Then the stamp is unchanged (naive local time, ADR-10).

### FR-015 Metadata extraction — MVP
Adapters MUST extract the device model and serial from (in order) the title line pattern, header metadata cells, and the filename pattern. The values are normalised: model trimmed and case-folded; serial digits only unless the descriptor allows letters.
* AC-015.1 Given FX-CSV-ELF-1, Then model = `Эльф`, serial = `19503113`, archive type = `daily`.
* AC-015.2 Given the file without its title line and named `elf_19503113_2026-11.csv`, Then serial = `19503113` from the filename.
* AC-015.3 Given no serial anywhere, Then VR-007 is raised and the file goes to the inbox for manual assignment.

**Tests:** TC-017, TC-018, TC-719

### FR-016 Column to channel mapping — MVP
Header labels MUST be normalised (03 §3.5 step 1) and mapped to `{channel, circuit, unit}` through the descriptor's synonym table. The suffix `_2` (or `2` after the channel token) selects circuit 2. Unmapped columns are kept as extra channels and reported (VR-010). The status columns are tokenised on `;`, empty tokens are dropped, and each token is normalised with the homoglyph fold.
* AC-016.1 Given the headers of FX-CSV-ELF-1, Then `V1_под` → vol_supply_m3/c1, `Причина ненаработки_2` → status/c2 and `Vc` → aux_volume_m3/c1.
* AC-016.2 Given `Tпод_Тобр;` with a Latin T and a Cyrillic Т, Then the token equals the dictionary code `TПОД_ТОБР`.
* AC-016.3 Given the 2021 legacy header set `Дата, tраб, V1, V2, T1, T2, Td, Q1`, Then the mapping is uptime_h, vol_supply_m3, vol_return_m3, temp_supply_c, temp_return_c, temp_delta_c, heat_gcal.

**Tests:** TC-019, TC-020, TC-021, TC-022, TC-026, TC-507, TC-709, TC-710

### FR-017 Auto-matching — MVP
A parsed file MUST be matched to the object whose device assignment has the same normalised model and serial and is active at the file's first stamp. Unmatched files go to the **inbox** with VR-008. If two objects match, the file is blocked with `object.serial_ambiguous` (INV-13). A user can manually assign an inbox file. If the file's serial differs from the chosen object's serial, VR-009 blocks unless the user confirms a device replacement event.
* AC-017.1 Given object O with serial 19503113, When FX-CSV-ELF-1 is uploaded, Then it is matched to O.
* AC-017.2 Given no matching object, Then the file is in the inbox.

**Tests:** TC-404, TC-405, TC-128, TC-129, TC-802

### FR-018 Declarative adapter descriptors — MVP (format and loader); Later (UI editor)
New export formats MUST be addable by placing a JSON descriptor (schema 06 §6.6) in `<data>/adapters/` or by uploading it through the admin API, without rebuilding the binary. Descriptors are validated against the schema at load time.
* AC-018.1 Given a descriptor for a fictitious device `TestMeter` placed in the adapters folder, When the service reloads adapters, Then a `TestMeter` CSV is parsed correctly with no code change.
* AC-018.2 Given a descriptor missing `header.synonyms`, Then loading fails with `adapter.schema_invalid` naming the JSON path.

**Tests:** TC-028, TC-911

### FR-019 Elf daily-archive adapter — MVP
The first adapter, `elf-daily-csv`, is a descriptor (`config/adapters/elf-daily-csv.json`) that handles the FX-CSV-ELF-1 format and the same data as `.xlsx` exports.
* AC-019.1 Given FX-CSV-ELF-1, When it is parsed, Then 34 records exist, the first on 2026-10-20 and the last on 2026-11-22, and the values match the golden canonical JSON.

**Tests:** TC-500, TC-720

## 4.3 Canonical store and periods

### FR-020 Canonical record store — MVP
Records MUST be stored per device and stamp with provenance (file sha256 and row). Re-parsing the same inputs in any order MUST yield the same canonical set (INV-08).
* AC-020.1 Given files A and B with disjoint stamps, When they are uploaded as A then B or as B then A, Then the record sets are equal.

**Tests:** TC-603, TC-406

### FR-021 Duplicates and conflicts — MVP
A record with the same device and stamp as an existing one, with all values equal within 1e-9, is a duplicate: it is not stored twice and VR-020 (info) is raised. With different values it is a conflict: both are kept as candidates, VR-021 blocks every report touching that stamp, and the user resolves it by choosing a source file. A later upload never wins silently.
* AC-021.1 Given two files with different values for 2026-10-22, Then VR-021 lists both values and both file names, and generation is blocked until resolution.

**Tests:** TC-100, TC-101, TC-718

### FR-022 Period computation — MVP
Given an object, a billing month and the effective rule plus any overrides and splits, the system MUST compute the ordered list of periods with their expected stamps.
* AC-022.1 See AC-003.1. Given a split at stamp 2026-10-05, Then billing month 2026-10 has periods `10.26` (stamps 24.09–05.10) and `10.26 2` (06.10–23.10).

**Tests:** TC-150, TC-154

### FR-023 Trimming — MVP
Only records whose stamps lie in the period are used. Records outside it are counted and reported (VR-042, info) and never affect the values.
* AC-023.1 Given FX-CSV-ELF-1 and period 11.26, Then stamps 20.10–23.10 are excluded and reported.

**Tests:** TC-114, TC-606

### FR-024 Overlap with existing reports — MVP
For every record whose stamp is covered by a Final, non-superseded report of the same object: if the values equal the values used in that report, VR-043 (info) is raised and the record is excluded from the new report. If they differ, VR-044 blocks and the UI offers "Regenerate previous report with new data". That action creates version n+1 of the previous report (FR-070) and marks its successors stale (FR-076).
* AC-024.1 Given `10.26 2` reproduced as Final and FX-CSV-ELF-1, When FX-CSV-ELF-1 is ingested, Then 20.10 and 21.10 raise VR-043 and 22.10 and 23.10 raise VR-044.
* AC-024.2 When the user regenerates `10.26 2` from the CSV values, Then its closing values are М1 35 535.1, М2 35 514.72, Q 194.31 and Тш 3 602.

**Tests:** TC-115, TC-116, TC-504, TC-408

### FR-025 Gaps — MVP
A missing expected stamp raises VR-040 (blocking by default). With the setting `gaps.policy` = `render_blank` (warning), the row is rendered with its date and blank value cells. Blank cells are excluded from AVERAGE automatically, contribute 0 to SUM, and are marked in the preview.
* AC-025.1 Given a period with stamp 2026-11-05 missing, Then VR-040 names 05.11.2026, and Final is blocked under the default policy.

**Tests:** TC-112, TC-717

### FR-026 Incomplete periods — MVP
When the data ends before the period end, the report MAY be generated as a Draft (VR-041 as a warning) but MUST NOT be finalised (VR-041 blocking at finalisation) unless the user closes the period early with a split (FR-027).
* AC-026.1 Given FX-CSV-ELF-1 and period 11.26, Then a draft is generated with 30 rows and Final is refused, naming the missing stamp 23.11.2026.

**Tests:** TC-113, TC-505

### FR-027 Mid-month split — MVP
A user MUST be able to split a period at a stamp D, with a reason (device replacement, counter reset, contract change, other + text). Part 1 covers stamps ≤ D and part 2 covers stamps > D. The opening of part 2 equals the closing of part 1 unless the split carries a reset or replacement event with new opening values. Splits are ChainEvents.
* AC-027.1 Given period 10.26 and a split at 05.10, Then two reports exist with the labels `10.26` and `10.26 2`, the start date of part 2 displays 05.10.2026, and Σ part 1 + Σ part 2 = Σ whole (INV-09).

**Tests:** TC-154, TC-412, TC-604

### FR-028 Report label and sheet naming — MVP
The label MUST be produced from `report.naming_pattern`, default `{MM}.{YY}{ suffix}`, where the month follows `label_rule`, and the suffix is empty for seq 1 and ` {seq}` for seq ≥ 2. Sheet names are sanitised to ≤ 31 characters without `[]:*?/\`. Duplicates within a workbook get ` (k)` appended.
* AC-028.1 Given billing month 2025-10 seq 2, Then the label is `10.25 2`.
* AC-028.2 Given the pattern `{YYYY}-{MM}#{seq}`, Then the label is `2025-10#2`.

**Tests:** TC-153, TC-155, TC-322

## 4.4 Counter chain

### FR-030 Chained opening values — MVP
The opening value of every cumulative counter MUST equal the closing value of the immediately preceding Final report of the same object, after the rounding policy (FR-033). Closing values are computed in code (decimal) and stored with the report version. They are never read back from the xlsx.
* AC-030.1 Given the reproduction of `10.25` with opening М1 171 789.8 and Σ V1_под 2 251.5, Then the opening of `10.25 2` is 174 041.3.

**Tests:** TC-156, TC-503, TC-600

### FR-031 Opening override with audit — MVP
Users with the `operator` or `admin` role MAY override any opening value with a mandatory reason. The override is stored as a ChainEvent (`opening_override`) with the author and time, shown in the report preview, and listed in the history.
* AC-031.1 Given an override without a reason, Then 422 and VR-047.
* AC-031.2 Given an override with a reason, Then VR-045 is not raised for that counter and the audit log contains old value, new value, reason and author.

**Tests:** TC-119, TC-157, TC-413, TC-807

### FR-032 Reset and replacement events — MVP
A `reset` or `replacement` event at stamp D defines new opening values for the first report after D (and for a replacement, the new serial). A chain discontinuity without such an event raises VR-045. A serial change without an event raises VR-048.
* AC-032.1 Given the chain 03.26 → 06.26 reproduced from the example, Then VR-045 is raised for all four counters until a reset event with openings М1 525.491, М2 522.415, Q 17.551, Тш 168 is recorded. After that the chain is valid.

**Tests:** TC-158, TC-120, TC-503

### FR-033 Carry-over rounding policy — MVP
Every profile counter MAY define `carry_decimals` (null = exact) and `carry_rounding` (`half_up` | `half_even` | `down`). The default is exact. The rounded opening is stored, and the rounding difference is shown in the preview.
* AC-033.1 Given Тш carry_decimals = 0 half_up and a previous closing of 27 346.98, Then the opening is 27 347.

**Tests:** TC-159, TC-503

### FR-034 Chain seeding — MVP
For an object without previous reports, opening values MUST come from either (a) manual entry with a reason or (b) "seed from existing report", which reads a chosen sheet of an uploaded finished workbook. In (b) the learner locates the summary block through the profile, takes the start values, and recomputes the closing values in code from the sheet's own raw data. The result is stored as a seeded virtual Final report (`origin = imported`).
* AC-034.1 Given the example workbook and sheet `10.26 2`, When seeding, Then the stored closing values are М1 35 583.9, М2 35 560.82, Q 194.41 and Тш 3 602, and VR-065 lists any stale dates found.

**Tests:** TC-160

## 4.5 Templates and profiles

### FR-040 Template upload — MVP
Admins and operators MUST be able to upload an `.xlsx` and choose a sample sheet (default: the last sheet). `.xlsm`, `.xls`, files with external links and files with macros are rejected (VR-066).

**Tests:** TC-421, TC-215
* AC-040.1 Given the example workbook, Then 13 sheets are listed and the `10.26 2` sheet is preselected.

### FR-041 Region detection — MVP
The learner MUST detect the title block, settings table, summary block, daily-table header, data rows (capacity), raw-data zone, totals row, signature block and foreign regions using the algorithm in 03 §3.5. A missing required region (daily header, data rows, totals) raises VR-067.
* AC-041.1 Given any example sheet, Then the regions found are: daily header at relative row 0, capacity 34 (32 formula rows plus 2 empty rows up to the totals), totals 36 rows below the header, a raw zone of 11 columns matching `elf-daily-csv`, a summary block with 4 counters (М1, М2, Q, Тш), and a foreign region of 80 cells.
* AC-041.2 Given a sheet with no totals label, Then VR-067 `totals`.

**Tests:** TC-200, TC-201, TC-202, TC-203, TC-204, TC-205, TC-206, TC-207, TC-208, TC-216

### FR-042 Binding proposals with confidence — MVP
For every display column, summary cell and title field, the learner MUST propose a binding (`channel` | `expression` | `constant` | `object_field` | `period_field` | `static`) with a confidence score (03 §3.5).
* AC-042.1 Given the example sheet, Then the date, uptime, V1, V2, М1, М2, imbalance, t1, t2, dt and Qот columns are proposed with ≥ 0.85. The constant columns (Ти, Тн, НС, ДС, М3, t3, Qг) are proposed as `constant 0` with 0.60–0.85 and need confirmation. The V3 column is proposed as `constant 0` with VR-061.

**Tests:** TC-209, TC-501

### FR-043 Formula semantics extraction and defect detection — MVP
The learner MUST derive each display column's expression from its row formulas, translate raw-zone references into channels, and detect: references to empty or unbound columns (VR-061), totals over inconsistent ranges (VR-062), nested aggregates (VR-063), static dates in the summary that contradict the sheet's data (VR-065), and foreign regions (VR-064). Every finding has a proposed fix that the user can accept.
* AC-043.1 Given the example sheet, Then the imbalance column has the expression `vol_supply_m3[1] - vol_return_m3[1]`, VR-062 lists the V3 total and VR-063 lists the Qот total.

**Tests:** TC-210, TC-211, TC-212, TC-213, TC-214

### FR-044 Confirmation UI — MVP
The wizard MUST render the sample sheet as a grid, overlay the detected regions, and list bindings with confidence chips: green ≥ 0.85, amber 0.60–0.85, red < 0.60. Every amber or red binding requires an explicit choice: confirm, re-bind to a channel, expression, constant or object field, or mark static. Activation is disabled while any VR-060 is open.
* AC-044.1 Given a draft with 8 amber bindings, When the user confirms 7, Then "Activate" stays disabled and shows "1 binding needs confirmation".

**Tests:** TC-220, TC-803

### FR-045 Versioned profiles — MVP
Profiles are scoped to an object, a group or the system default. Every activation creates an immutable version (n+1) with the JSON hash, author and time. Reports reference the exact profile version. Old versions remain readable.
* AC-045.1 Given profile v1 used by report R, When v2 is activated, Then R still references v1, and regenerating R uses v2 only if the user selects "use current profile".

**Tests:** TC-217, TC-218

### FR-046 Profile test-run — MVP
Before activation the user MUST be able to test-run the draft on the sample sheet's own raw data and opening values. The result shows the generated sheet next to the sample with differences highlighted: expected differences (fixed defects) are labelled with their VR, unexpected ones in red.
* AC-046.1 Given the example sample sheet, Then the only differences are the totals and averages corrected by FR-053/FR-054, the dates corrected by FR-055/FR-059, and the cleared foreign region.

**Tests:** TC-502, TC-421

### FR-048 Layout robustness of learning and rendering — MVP
Template learning and rendering MUST tolerate shifted, reordered and renamed columns, a changed number of daily rows, changed merges, a moved summary or totals block and a missing raw zone. When an anchor cannot be resolved, the pipeline MUST stop with VR-067 or VR-060. It must never bind silently to a wrong cell.
* AC-048.1 Given the example template with the t1 and t2 display columns swapped, When a report is generated, Then t1 values appear under the t1 label and every total equals the oracle.
* AC-048.2 Given the example template without a raw zone, When it is learned and rendered, Then the profile uses `ref_mode = value` and the numbers equal the oracle.
* AC-048.3 Given any template mutation from 07 §7.4 combined with any input mutation, Then the output equals the oracle or the run stops with the listed rule ID.

**Tests:** TC-700, TC-701, TC-702, TC-703, TC-704, TC-705, TC-706, TC-707, TC-708, TC-721

### FR-047 Profile export and import — Later
Profiles can be exported and imported as JSON (schema 06 §6.5) between installations.

**Tests:** TC-219
* AC-047.1 Given an export of profile P v3, When it is imported on another instance, Then a new profile with an identical JSON hash exists as a draft.

## 4.6 Generation

### FR-050 Workbook cloning and packaging — MVP
Generation MUST load the template workbook of the profile version, keep the sample sheet only, rename it to the report label, and write bindings. Package modes: (a) one report per `.xlsx`; (b) an **object journal** containing every Final, non-superseded report of an object as sheets in chronological order, each cloned from its own profile version's template.
* AC-050.1 Given an object with 13 Final reports, When the journal is downloaded, Then it has 13 sheets named by label in chronological order.

**Tests:** TC-321, TC-423, TC-313

### FR-051 Raw-zone injection — MVP
If the profile has a raw zone, the canonical records MUST be written into it in the profile's column order, as typed values: stamps as date serials, numbers as numbers, status codes as text joined with `;` and a trailing `;` (as in the source).
* AC-051.1 Given period 10.26 2 regenerated from the CSV, Then the raw zone holds 18 rows whose date cells are numeric with a date format.

**Tests:** TC-309

### FR-052 Row formula generation — MVP
Display cells MUST get formulas built from the binding expressions according to rule R1 (03 §3.5), or values according to R2. Constant bindings write the constant.
* AC-052.1 Given the binding imbalance = V1 − V2 and display columns resolved at runtime, Then each data row's formula is `=<V1 col>{r}-<V2 col>{r}`.

**Tests:** TC-300, TC-301, TC-308

### FR-053 Unused rows and overflow — MVP
Rules R3 and R4 MUST be applied: unused rows are cleared (default) or deleted or hidden according to the profile, and missing capacity is added by inserting styled rows.
* AC-053.1 Given 6 records and capacity 34, Then 28 rows are cleared and the AVERAGE of t1 equals the mean of the 6 values (72.17 for `10.25`).
* AC-053.2 Given 40 records and capacity 34, Then 6 rows are inserted, the totals and signature move down by 6, and the merges in the inserted rows match the data rows.

**Tests:** TC-303, TC-304, TC-305, TC-704

### FR-054 Totals generation — MVP
The totals row MUST contain one aggregate per bound column, using the binding's function over exactly the data rows (rule R5). Inconsistent ranges and nested aggregates are never emitted.
* AC-054.1 Given 18 data rows, Then every aggregate references the same first and last data row.

**Tests:** TC-302, TC-315

### FR-055 Summary block — MVP
The start date displays the period start (stamp_semantics-aware: under `interval_end` it is the first stamp minus 1 day), the end date displays the last stamp, and the difference row shows closing − opening. Opening values are constants and closing values are formulas (R6). Dates are never copied from the template.
* AC-055.1 Given period 11.26 of rule {23, interval_end}, Then start shows 23.10.2026 and end shows 23.11.2026.

**Tests:** TC-306, TC-214

### FR-056 Title fields — MVP
Title fields are filled from the period and the object: month name (Russian nominative lower-case by default, configurable case and language), year (`{YYYY} г.`), contract (`Договор № {contract_number}`), organisation, and an address line rendered from a profile string template with placeholders `{address}`, `{device_model}`, `{device_serial}`, `{responsible_person}`, `{phone}`.
* AC-056.1 Given billing month 2026-11, Then the month cell is `ноябрь` and the year cell is `2026 г.`.

**Tests:** TC-307

### FR-057 Constant and not-measured fields — MVP
Bindings of type `constant` render the given value (default 0) and are labelled "not measured" in the preview. They are excluded from reconciliation except for an equality check.

**Tests:** TC-308
* AC-057.1 Given Ти bound to constant 0, Then every Ти data cell and its total are 0 and the preview marks the column "not measured".

### FR-058 Recalculation and cached values — MVP
After writing, the workbook MUST be recalculated by LibreOffice headless (when available), so the saved file carries cached values. `fullCalcOnLoad` is set. If LibreOffice is unavailable, the excelize evaluator fills cached values and VR-070 is raised. With `recalc.required = true`, Final is blocked until a LibreOffice pass succeeds.
* AC-058.1 Given a generated report, When it is opened by a reader that does not recalculate (openpyxl `data_only`), Then the totals cells contain numbers equal to the independent calculation.

**Tests:** TC-317, TC-318, TC-506

### FR-059 Date and number formats — MVP
Date cells get the profile date format (default `dd.mm.yyyy`). Numeric cells keep the template's number format unless the profile overrides it.

**Tests:** TC-310, TC-314
* AC-059.1 Given a template whose date cells are formatted `mm-dd-yy`, Then the generated date cells use `dd.mm.yyyy`.

### FR-060 Foreign region policy — MVP
Every foreign region in a profile has a policy, `clear` (default) or `keep`, chosen in the wizard.

**Tests:** TC-311, TC-208
* AC-060.1 Given the example's foreign region with policy `clear`, Then those cells are empty in the output and their styles are unchanged.

### FR-061 Deterministic output — MVP
The **content hash** (SHA-256 over sheet XML, sharedStrings, styles and workbook XML, after removing `docProps/*` timestamps and LibreOffice volatile attributes) MUST be equal for equal inputs (INV-07).

**Tests:** TC-312, TC-602
* AC-061.1 Given the same inputs generated twice on different days, Then the content hashes are equal.

## 4.7 Workflow

### FR-070 Report lifecycle — MVP
States and transitions are as in 02 §2.5. Final versions are immutable. Regenerating a Final report creates version n+1 in Draft. When n+1 is finalised, n becomes Superseded.
* AC-070.1 Given Final v1, When the user regenerates, Then v2 is a Draft and v1 is unchanged and still downloadable.

**Tests:** TC-408, TC-126

### FR-071 Preview — MVP
The UI MUST show, before download: the summary (opening, closing, difference per counter, with override and event markers), the daily table (as rendered values from the independent calculation), the totals, and the validation panel grouped by severity with links to rows.
* AC-071.1 Given a draft, Then the preview's numbers equal the reconciliation values (TC-420).

**Tests:** TC-420, TC-804

### FR-072 Download — MVP
Users can download a report version (`.xlsx`), a batch (`.zip` of reports plus `summary.csv`) and an object journal. Draft downloads are watermarked: the filename gets the suffix `_DRAFT` and a defined name `YP_STATUS="DRAFT"` is written.
* AC-072.1 Given a draft, Then the filename ends with `_DRAFT.xlsx`.

**Tests:** TC-410, TC-805

### FR-073 History — MVP
Per object, the system lists all report versions with label, period, status, author, created at, profile version, input hash, opening and closing values, and the diff to the previous version.

**Tests:** TC-409, TC-805
* AC-073.1 Given a report with versions v1 (Superseded) and v2 (Final), Then the history lists both with their profile versions and input hashes, and shows the closing-value differences between them.

### FR-074 Batch generation — MVP
Users MUST be able to start a batch for a billing month over a selection of objects (explicit list, group, or all active). Each object is processed independently. Failures are recorded per object and do not stop the batch. The batch survives restarts and can be cancelled. The result screen shows counts by outcome (Final-ready, Draft with warnings, Blocked, Failed) and links.
* AC-074.1 Given 50 objects where one has a blocking VR, Then 49 reports are generated, 1 is Blocked with its rule IDs, and the batch status is `completed_with_issues`.
* AC-074.2 Given a restart mid-batch, Then the remaining items resume and no item is processed twice.

**Tests:** TC-411, TC-806, TC-908

### FR-075 Batch upload summary — MVP
After a multi-file upload, the UI MUST show per file: adapter, serial, matched object, record count, stamp range and validation counts, plus an inbox of unmatched files.

**Tests:** TC-404, TC-802
* AC-075.1 Given a zip with 3 matching files and 1 unmatched file, Then the summary shows 3 matched rows with adapter, serial, record count and stamp range, and 1 file in the inbox.

### FR-076 Stale cascade — MVP
When a report version's closing values change (new version finalised), every later report in the same chain becomes Stale (VR-053 blocks finalising them). The UI offers "regenerate successors", which runs a batch in chronological order.
* AC-076.1 Given `10.26 2` regenerated with new closings, Then the draft 11.26 shows VR-053 until it is regenerated with the new openings.

**Tests:** TC-124, TC-408

## 4.8 Validation

### FR-080 Validation engine — MVP
All rules in 05 MUST be implemented as pure functions `(context) → []Result`, registered in a catalogue with ID, default severity, scope, parameters and message keys (ru, en). Results are persisted with their location (file + row, stamp, report cell role).

**Tests:** TC-127, TC-418
* AC-080.1 Given the rule catalogue, Then every rule has an ID, a default severity, a scope and ru and en message keys, and every result stored after a run carries its location.

### FR-081 Gating and acknowledgement — MVP
Finalisation MUST be refused while any blocking result exists. Warnings must be acknowledged, individually or in bulk with a comment of ≥ 5 characters. Acknowledgements are audited and reset when the version's inputs change.
* AC-081.1 Given one warning unacknowledged, Then finalize returns 409 `report.unacknowledged_warnings`.

**Tests:** TC-126, TC-407

### FR-082 Severity configuration — MVP
Admins may change rule severities per system, group or object within each rule's `allowed_severities`. Rules marked `locked` (for example VR-071, VR-044 and VR-045) cannot be downgraded.
* AC-082.1 Given an attempt to set VR-071 to warning, Then 422 `validation.severity_locked`.

**Tests:** TC-125

### FR-083 Status-code dictionary — MVP
Admins manage status codes per adapter: code, normalised form, description (ru/en), class (`ok`, `no_flow`, `temp_diff`, `fault`, `power`, `other`), `affects_totals` (`include` | `exclude_from_averages` | `exclude_all`, default `include`) and `severity_if_present`. Seeded with `Ok`, `Vпод_min`, `Vобр_min` and `Tпод_Тобр` (observed). Descriptions are left for the user to fill in (AQ-04).

**Tests:** TC-106, TC-107, TC-422
* AC-083.1 Given the status code `Vпод_min` with `affects_totals = exclude_from_averages`, When a report contains a day with that code, Then that day's temperature values are excluded from the AVERAGE totals and still counted in the SUM totals.

## 4.9 Platform

### FR-090 Authentication and roles — MVP
Login with username and password, roles as in 03 §3.9, and the first-run admin created by `yourpipe user create --admin` or by the setup page shown only while no users exist.
* AC-090.1 Given a viewer, When they POST to `/api/v1/reports`, Then 403.

**Tests:** TC-414, TC-800, TC-905

### FR-091 API tokens — MVP

**Tests:** TC-415
Tokens with scopes and expiry for integrations (03 §3.9).
* AC-091.1 Given a token with scope `read`, When it calls `POST /api/v1/uploads`, Then 403 `auth.scope_missing`.

### FR-092 Audit log — MVP
Every state-changing request writes `{ts, actor, action, entity, entity_id, before_hash, after_hash, details}` (details exclude file contents).

**Tests:** TC-419
* AC-092.1 Given an object update, Then one audit row with action `object.update` exists.

### FR-093 Settings — MVP
A settings page and API with precedence env > .env > DB > default. Env-pinned values are read-only in the UI.

**Tests:** TC-416
* AC-093.1 Given `YP_RECALC_WORKERS=2` set in the environment, When an admin tries to change that setting through the API, Then 409 `settings.env_pinned` and the UI shows the field locked.

### FR-094 Backup and restore — MVP
As in 03 §3.12.

**Tests:** TC-417, TC-909
* AC-094.1 Given a backup taken after 10 reports, When it is restored into an empty data dir, Then all reports are downloadable and their content hashes match.

### FR-095 Internationalisation — MVP
UI and messages in Russian (default) and English. Every user-facing string, including every VR message, is a translation key present in both files (TC-418). Numbers and dates are displayed in the locale format (ru: `1 234,56`, `23.10.2026`).

**Tests:** TC-418, TC-808
* AC-095.1 Given the locale switched to en, Then every page shows English strings, and the CI key-parity check passes with no missing keys.

### FR-096 Two-factor authentication — Later
TOTP enrolment and verification for users.

**Tests:** TC-414
* AC-096.1 Given a user with TOTP enabled, When they log in with the correct password and no code, Then 401 `auth.totp_required`.

### FR-097 PostgreSQL option — Later
`YP_DB_TYPE=postgres` and `YP_DB_DSN` select PostgreSQL. The test suite runs against both databases in CI.

**Tests:** TC-913
* AC-097.1 Given `YP_DB_TYPE=postgres`, When the CI suite runs, Then all integration tests pass on PostgreSQL as they do on SQLite.

## 4.10 Non-functional requirements

### NFR-001 Single deployable — MVP
One binary per platform serves the UI and the API. Only LibreOffice is optional and external.
* AC-N001.1 Given the release binary on a clean Debian host without LibreOffice, When it is started, Then `/` serves the SPA, `/api/v1/healthz` returns 200, and `/readyz` reports `recalc: unavailable`.

**Tests:** TC-900, TC-914

### NFR-002 Performance — MVP
On 4 vCPU and 8 GB RAM:

* parse a 400-row CSV in ≤ 200 ms p95;
* render one report (excluding recalculation) in ≤ 800 ms p95;
* LibreOffice recalculation in ≤ 4 s per workbook p95 in chunked mode;
* a batch of 1 000 objects end-to-end in ≤ 30 min with `YP_RECALC_WORKERS=4`;
* RSS ≤ 1.5 GB during a batch;
* API list endpoints ≤ 300 ms p95 at 10 000 objects.
* AC-N002.1 Given the perf fixture set (07 §7), When the benchmark suite runs, Then all p95 targets hold.

**Tests:** TC-901, TC-902

### NFR-003 Numeric correctness — MVP
All sums, differences and chain values use decimal arithmetic. Displayed and reconciled values differ from the exact decimal result by ≤ 1e-9.
* AC-N003.1 Given 10 000 random daily values with 3 decimals, Then the decimal Σ equals the exact integer-scaled Σ.

**Tests:** TC-903, TC-316

### NFR-004 Workbook fidelity and compatibility — MVP
Outputs open in Excel 2016+ and LibreOffice 7+ without a repair prompt. They validate against the ECMA-376 transitional schemas for the sheet, styles and workbook parts. Merges, column widths, row heights, fonts, borders and page setup outside the modified rows equal the template (INV-11).
* AC-N004.1 Given any generated report, Then the OOXML schema validation passes and the structural diff against the template is empty outside bound cells.

**Tests:** TC-313, TC-904, TC-506

### NFR-005 Security — MVP
As in 03 §3.9.
* AC-N005.1 Given 6 failed logins, Then the 6th returns 429.
* AC-N005.2 Given an `.xlsm` upload, Then 415 and VR-066.

**Tests:** TC-905, TC-425, TC-426

### NFR-006 Privacy in logs — MVP
Logs and metrics never contain organisation names, addresses, phone numbers, contract numbers or plain serials.
* AC-N006.1 Given a full E2E run with the real fixtures, When all logs are scanned for fixture PII strings, Then there are 0 hits.

**Tests:** TC-906

### NFR-007 Observability — MVP
Metrics, health and readiness as in 03 §3.10.

**Tests:** TC-907
* AC-N007.1 Given a running instance, When `/metrics` is scraped with the admin token, Then all metric names from 03 §3.10 are present, and `/readyz` returns 503 while the blob directory is not writable.

### NFR-008 Reliability — MVP
Jobs are persisted, and the claim, heartbeat and resume cycle is idempotent per item. File writes are atomic (temp + fsync + rename). A crash never leaves a report version marked Final without its blob.
* AC-N008.1 Given kill -9 during a batch, When the service restarts, Then it resumes and every completed item exists exactly once.

**Tests:** TC-908

### NFR-009 Backup objectives — MVP
RPO ≤ 24 h (nightly), RTO ≤ 15 min for 10 GB of data.

**Tests:** TC-909
* AC-N009.1 Given a 10 GB data directory, When a restore is timed on the reference host, Then it completes in ≤ 15 min and the nightly backup job is scheduled.

### NFR-010 Accessibility and UX — MVP
WCAG 2.1 AA for the main flows: keyboard-operable wizard and tables, and an axe scan with 0 serious violations. Every validation message names the place (date and column label) and the action.

**Tests:** TC-910
* AC-N010.1 Given the main flows (login, upload, wizard, report), When axe runs, Then there are 0 serious or critical violations.

### NFR-011 Determinism — MVP
See FR-061 and INV-07.

**Tests:** TC-602
* AC-N011.1 Given identical inputs generated twice, Then the content hashes are equal.

### NFR-012 Extensibility — MVP
A new export format with known channels requires only a descriptor. A new layout requires only a profile. Neither requires a core code change (TC-911).

**Tests:** TC-911
* AC-N012.1 Given a new descriptor and a new profile placed in `testdata`, When the suite runs, Then a report is generated with no Go code change.

### NFR-013 Browser support — MVP
The latest two versions of Chrome, Edge and Firefox, and Yandex Browser (Chromium).

**Tests:** TC-912
* AC-N013.1 Given each supported browser, When the smoke suite runs, Then login, upload and download succeed.

### NFR-014 Fail loudly — MVP
No report version may become Final, and no file may be downloaded without the `_DRAFT` marker, unless reconciliation passed (VR-071 clear) and no blocking result exists. A pipeline error is surfaced with a rule ID or error code and never swallowed.
* AC-N014.1 Given a reconciliation mismatch, Then finalize returns 409 and the download filename carries `_DRAFT`.

**Tests:** TC-915, TC-721

### NFR-015 API contract conformance — MVP
Every endpoint MUST be described in `api/openapi.yaml`, and every response produced by the integration suite MUST validate against it. The TypeScript client is generated from the same file.
* AC-N015.1 Given the integration suite, When each response is validated against the OpenAPI document, Then there are 0 schema violations, and regenerating the TS client produces no diff.

**Tests:** TC-424, TC-913
