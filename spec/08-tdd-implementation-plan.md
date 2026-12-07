# 08 — TDD-ordered implementation plan (Phase 5)

Rules for every slice:

1. **Red.** Write the listed tests, named after their TC IDs, and commit them failing. CI is allowed to be red only on that slice branch.
2. **Green.** Write the minimal code that makes them pass. Do not change any test assertion during Green.
3. **Refactor.** Restructure with all tests green. Run the coverage gate.
4. **Done when** all slice tests and all earlier slices' tests pass and the "done" checks hold.

Slices are ordered by dependency. A slice never needs code from a later slice; fakes are used instead (for example, an in-memory repository in SL-09). Every TC appears under "Red" in exactly one slice (verified by `check_spec.py`).

```mermaid
flowchart LR
  SL00 --> SL01 --> SL02 --> SL03 --> SL04 --> SL05 --> SL06 --> SL07
  SL07 --> SL08 --> SL09
  SL05 --> SL10 --> SL11 --> SL12 --> SL13 --> SL14 --> SL15
  SL09 --> SL15
  SL00 --> SL16 --> SL17 --> SL18
  SL15 --> SL18 --> SL19
  SL18 --> SL20
  SL18 --> SL21
```

---

### SL-00 — Repository skeleton, build and CI
**Requirements:** NFR-001, NFR-012 (layering), FR-095 (key parity scaffold)
**Red:** TC-900, TC-913, TC-914
**Green:**
* `cmd/yourpipe` with the `run` subcommand.
* Gin router with `/api/v1/healthz`.
* `internal/web/dist` embed with a placeholder SPA built by Vite (Vue 3 + TS template).
* Makefile targets `build`, `test`, `lint`, `golden-check`.
* Dockerfile, compose file, systemd unit.
* GitHub Actions: Go, Node, LibreOffice image, coverage gate, import-layering test.

**Refactor:** extract `internal/config`.
**Done when:** `make build && ./yourpipe run` serves the SPA and healthz; the CI pipeline is green on the skeleton tests.

### SL-01 — Text decoding
**Requirements:** FR-012, VR-001
**Red:** TC-001, TC-002, TC-003, TC-004, TC-005, TC-006
**Green:** `textio.Decode(bytes) (Text, Encoding, error)` with BOM sniffing, a strict UTF-8 attempt, a cp1251 fallback with the letter-ratio heuristic, and EOL splitting.
**Refactor:** table-driven encodings list.
**Done when:** the real fixture decodes to 36 lines, the first being the title.

### SL-02 — Dialect, numbers, rows
**Requirements:** FR-013, VR-006, VR-012, VR-013
**Red:** TC-007, TC-008, TC-009, TC-023, TC-024, TC-025, TC-030
**Green:**
* `textio.DetectDialect`, an RFC 4180 reader wrapper with trailing-empty-field trimming.
* `textio.ParseDecimal(s, sep)` returning `decimal.Decimal`.

**Refactor:** share the error type `textio.CellError{Row, Col, Value, RuleID}`.
**Done when:** all dialect permutations of the fixture parse to the same cells.

### SL-03 — Dates and alignment
**Requirements:** FR-014, VR-004, VR-005, VR-011, ADR-10
**Red:** TC-010, TC-011, TC-012, TC-013, TC-014, TC-015, TC-016, TC-161
**Green:** a format list compiler; per-column format inference with the daily-sequence disambiguation; alignment to 00:00 with ±59 s tolerance; `civil.DateTime` type.
**Refactor:** separate inference from parsing.
**Done when:** the fixture yields 34 aligned stamps and the ambiguous set yields VR-005.

### SL-04 — Labels, descriptors, sniffing, column mapping, metadata
**Requirements:** FR-011, FR-015, FR-016, FR-018, VR-002, VR-003, VR-007, VR-010
**Red:** TC-017, TC-018, TC-019, TC-020, TC-021, TC-022, TC-026, TC-027, TC-028, TC-029
**Green:**
* `textio.NormalizeLabel` with the homoglyph fold.
* `adapter/descriptor` loader with JSON Schema validation (`santhosh-tekuri/jsonschema`).
* Header-row search, synonym mapping, circuit suffix, status tokenisation.
* Title, metadata and filename serial extraction.
* Adapter registry and `Sniff`.

**Refactor:** move the dictionaries to `config/dictionaries/*.json`.
**Done when:** the Elf descriptor maps all 11 columns; the legacy header set maps through the same descriptor.

### SL-05 — Elf adapter end-to-end and the canonical model
**Requirements:** FR-019, FR-020 (model only), NFR-003
**Red:** TC-500, TC-605, TC-903
**Green:**
* `canonical.Archive/Record/ChannelKey` and the derivation rules (М = V × density).
* The generic descriptor adapter `Parse`.
* `testdata/tools/csv_to_canonical.py` and the golden JSON, produced and reviewed before this slice's Green step.

**Refactor:** canonical JSON serialisation (sorted keys, decimal strings) shared with the golden tooling.
**Done when:** the golden JSON matches; the dialect round-trip property holds for 10 000 nightly runs.

### SL-06 — Canonical store and duplicates
**Requirements:** FR-020, FR-021, VR-020, VR-021, INV-08
**Red:** TC-100, TC-101, TC-603
**Green:** GORM models and migrations for `blobs`, `uploads`, `upload_files`, `devices`, `records`, `record_values` and `record_conflicts`; a merge service with duplicate and conflict detection.
**Refactor:** the repository interfaces used by later slices' fakes.
**Done when:** uploading the fixture in any file order gives equal record sets.

### SL-07 — Record-level validators and the rule catalogue
**Requirements:** FR-080, FR-083 (dictionary lookup), VR-022…VR-030
**Red:** TC-102, TC-103, TC-104, TC-105, TC-106, TC-107, TC-108, TC-109, TC-110, TC-111, TC-127
**Green:**
* The `validate` engine: catalogue JSON, `Rule` interface, parameter resolution.
* Rules VR-022…VR-030.
* The status-code dictionary seeded with the observed codes.

**Refactor:** shared helpers for locations and messages; ru and en message files.
**Done when:** the catalogue meta-test passes for the rules implemented so far, and the stubs registered for later rules fail that test until implemented (expected failure list tracked in the test).

### SL-08 — Period engine
**Requirements:** FR-003, FR-022, FR-023, FR-025, FR-026, FR-027 (period part), FR-028, VR-040, VR-041, VR-042, VR-050
**Red:** TC-150, TC-151, TC-152, TC-153, TC-154, TC-155, TC-112, TC-113, TC-114, TC-122, TC-606
**Green:** `period.Rule.Periods(month, events)`, `period.Trim`, `period.Coverage`, naming and sanitising.
**Refactor:** the pure-function API (no DB).
**Done when:** the worked example in 02 §2.7 is reproduced exactly.

### SL-09 — Counter chain and events
**Requirements:** FR-030, FR-031, FR-032, FR-033, FR-027 (chain part), VR-045…VR-049, VR-053, INV-02, INV-04, INV-09
**Red:** TC-156, TC-157, TC-158, TC-159, TC-117, TC-118, TC-119, TC-120, TC-121, TC-124, TC-600, TC-604, TC-607
**Green:** `chain.Compute(prevClosing, events, records, policy) → openings, closings`; event types; rounding modes; the stale predicate.
**Refactor:** decimal-only arithmetic, enforced by the lint rule from TC-903.
**Done when:** the properties hold under 10 000 runs.

### SL-10 — Formula AST and the independent calculator
**Requirements:** FR-052 (AST), ADR-07, NFR-003
**Red:** TC-300, TC-316
**Green:**
* `xlsx/formula`: AST, parser for profile expressions, A1 renderer with column-letter arithmetic.
* `reconcile/calc.go`: independent decimal calculator over canonical records and bindings.

**Refactor:** keep `reconcile` free of imports from `xlsx/formula` (enforced by the layering test).
**Done when:** the calculator reproduces the `10.25` sums and averages of 01 §1.5.

### SL-11 — Template learning: regions
**Requirements:** FR-040 (parsing), FR-041, VR-064, VR-067
**Red:** TC-200, TC-201, TC-202, TC-203, TC-204, TC-205, TC-206, TC-207, TC-208, TC-216
**Green:** `template/learn` cell model on top of excelize (values, formulas, merges, styles); the region detectors in the order of 03 §3.5.
**Refactor:** detector plug-in list with a per-detector confidence.
**Done when:** the regions are detected identically on all 13 example sheets and on legacy `06.21`.

### SL-12 — Bindings, scoring, defect findings, profiles
**Requirements:** FR-042, FR-043, FR-044 (API side), FR-045, FR-047, VR-060…VR-063, VR-065, VR-066
**Red:** TC-209, TC-210, TC-211, TC-212, TC-213, TC-214, TC-215, TC-217, TC-218, TC-219, TC-220, TC-501, TC-507
**Green:**
* The confidence scorer.
* Formula-pattern extraction (row-relative normalisation) and the raw-reference → channel translation.
* The defect detectors.
* The profile JSON Schema, versioning service and resolution.

**Refactor:** the shared anchor resolver, also used by the renderer.
**Done when:** the learn golden for `10.26 2` matches and the legacy sheet maps its different raw columns correctly.

### SL-13 — Renderer (clone and inject)
**Requirements:** FR-050…FR-057, FR-059…FR-061, VR-051, VR-072…VR-074, INV-05…INV-07, INV-11
**Red:** TC-301, TC-302, TC-303, TC-304, TC-305, TC-306, TC-307, TC-308, TC-309, TC-310, TC-311, TC-312, TC-313, TC-314, TC-315, TC-321, TC-322, TC-601, TC-602
**Green:**
* `xlsx/render`: load the template, delete the other sheets, rename.
* Anchor resolution, raw-zone writing, row formulas (R1/R2), unused rows (R3), overflow (R4), totals (R5), summary (R6), dates (R7), `fullCalcOnLoad` (R8).
* Title fields, the foreign-region policy, the journal assembly.
* `xlsx/inspect` structural diff and content hash.

**Refactor:** separate "plan" (a list of cell writes) from "apply" (excelize). Tests compare plans where possible.
**Done when:** the properties hold; regeneration of `10.25` shows only the expected differences.

### SL-14 — Recalculation and reconciliation
**Requirements:** FR-058, VR-070, VR-071, VR-075, NFR-004, NFR-014
**Red:** TC-317, TC-318, TC-319, TC-320, TC-502, TC-506, TC-915
**Green:** the `recalc` LibreOffice pool (temp profile dirs, chunked conversion, timeouts) and the excelize fallback; the `reconcile.Compare`; the gating flag on the report version.
**Refactor:** a `recalc.Engine` interface for the test fake.
**Done when:** all 13 example sheets regenerate and reconcile; the tampered workbook is caught.

### SL-15 — Report service, lifecycle and chain over real data
**Requirements:** FR-024, FR-034, FR-070, FR-076, FR-081, FR-082, VR-043, VR-044, VR-052
**Red:** TC-115, TC-116, TC-123, TC-125, TC-126, TC-160, TC-503, TC-504, TC-505
**Green:** the `report` service (generate, validate, acknowledge, finalize, regenerate, supersede, stale cascade); seeding from an existing workbook; overlap detection against Final reports; severity overrides.
**Refactor:** an explicit state machine type with a transition table test.
**Done when:** the golden chain over 13 sheets and the CSV scenario reproduce 01 §1.4 and §1.6.

### SL-16 — Web platform: auth, settings, audit, i18n, contract
**Requirements:** FR-090, FR-091, FR-092, FR-093, FR-095, NFR-005, NFR-007
**Red:** TC-414, TC-415, TC-416, TC-418, TC-419, TC-424, TC-425, TC-426, TC-905, TC-907
**Green:**
* Users, sessions, CSRF, rate limiting, tokens and the role/scope middleware.
* The settings service with env precedence and the audit middleware.
* Translation files and the `api/openapi.yaml` skeleton with the contract-test harness.
* Upload guards, metrics and readiness.

**Refactor:** a middleware chain table.
**Done when:** the role matrix and the OpenAPI validation pass for the endpoints implemented so far.

### SL-17 — Registry and upload API
**Requirements:** FR-001, FR-002, FR-004, FR-010, FR-017, FR-075, FR-083 (CRUD), VR-008, VR-009
**Red:** TC-400, TC-401, TC-402, TC-403, TC-404, TC-405, TC-406, TC-128, TC-129, TC-422
**Green:** the controllers and services for organisations, groups, objects, devices and assignments; bulk import; the upload pipeline job (decode → adapter → store → validate → match); inbox and assign; status-code CRUD.
**Refactor:** request validation via struct tags plus a problem+json mapper.
**Done when:** the CSV fixture uploaded through HTTP lands on the right object with stored results.

### SL-18 — Reports API, batches and jobs
**Requirements:** FR-046, FR-071, FR-072, FR-073, FR-074, FR-027 (API), FR-031 (API), FR-050 (journal), NFR-008
**Red:** TC-407, TC-408, TC-409, TC-410, TC-411, TC-412, TC-413, TC-420, TC-421, TC-423, TC-908
**Green:** the persistent job queue (claim, heartbeat, resume), batch orchestration, the report endpoints, preview, downloads, zip and the profile test-run endpoint.
**Refactor:** the job kinds registry.
**Done when:** a batch of 50 synthetic objects completes and kill -9 recovery works.

### SL-19 — Layout-robustness suite and extensibility
**Requirements:** ADR-04, NFR-012, NFR-014
**Red:** TC-700, TC-701, TC-702, TC-703, TC-704, TC-705, TC-706, TC-707, TC-708, TC-709, TC-710, TC-711, TC-712, TC-713, TC-714, TC-715, TC-716, TC-717, TC-718, TC-719, TC-720, TC-721, TC-911
**Green:** the `testdata/tools/mutate` package; fix whatever the mutations expose. Expected weak spots: anchor search windows, summary block placement, unmerged date cells.
**Refactor:** promote fixes into the dictionaries or detectors, not into special cases.
**Done when:** the full cartesian meta-test passes.

### SL-20 — Frontend and E2E
**Requirements:** FR-044 (UI), FR-071 (UI), FR-095 (UI), NFR-010, NFR-013
**Red:** TC-800, TC-801, TC-802, TC-803, TC-804, TC-805, TC-806, TC-807, TC-808, TC-910, TC-912
**Green:**
* Vue screens per 03 §3.7, the generated API client, and Pinia stores.
* The wizard grid overlay (canvas rendering of the template cells with region highlights) and the validation panel.
* Component tests (Vitest) written before each component.

**Refactor:** shared table and confidence-chip components.
**Done when:** all E2E flows pass on Chromium; nightly on Firefox.

### SL-21 — Operations: backup, performance, privacy, compatibility
**Requirements:** FR-094, NFR-002, NFR-004, NFR-006, NFR-009
**Red:** TC-417, TC-901, TC-902, TC-904, TC-906, TC-909
**Green:** the backup and restore CLI and cron; performance tuning (template cache, chunked LibreOffice); the PII scan job; the OOXML schema validation harness.
**Refactor:** —
**Done when:** the nightly NFR suite is green on the reference runner.

## 8.1 MVP cut

The MVP is SL-00 … SL-21 with all MVP-tagged requirements. Later phase: FR-047 (profile import UI and API beyond the JSON round trip covered in TC-219), FR-096 (TOTP), FR-097 (PostgreSQL), the adapter-descriptor UI editor, a Windows build, and additional device adapters driven by real exports.
