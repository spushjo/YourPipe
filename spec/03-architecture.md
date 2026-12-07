# 03 — Architecture (Phase 2)

## 3.1 What 3x-ui actually does (inspected 2026-12-07, commit `a521c531`)

| Aspect | Observation (path in MHSanaei/3x-ui) | Adopted? |
|---|---|---|
| Language / runtime | Go module `github.com/mhsanaei/3x-ui/v3`, `go 1.27.4` (`go.mod`) | **Yes**: Go backend |
| HTTP framework | `gin-gonic/gin`, `gin-contrib/gzip`, `gin-contrib/sessions` (`go.mod`, `internal/web/web.go`) | **Yes** |
| Single deployable | Vite builds the SPA into `internal/web/dist`, which is embedded with `//go:embed all:dist` (`internal/web/web.go:61`). Translations are embedded with `//go:embed translation/*` (`web.go:54`). | **Yes**: one binary |
| Frontend | React 19 + Ant Design 6 + Vite 8 + Vitest + Storybook (`frontend/package.json`) | **Pattern only.** We use Vue 3 + TypeScript + Vite + Ant Design Vue (the same design language). |
| Persistence | GORM with SQLite (`mattn/go-sqlite3`, WAL, `busy_timeout=10000`, `internal/database/db.go:3607-3622`) and optional Postgres (`XUI_DB_TYPE`, `XUI_DB_DSN`, `internal/config/config.go:181-193`) | **Yes**: SQLite default. Postgres in a later phase (FR-097). |
| Settings | Key/value table `Setting{Key, Value}` (`internal/database/model/model.go:879`), plus env vars `XUI_*` (`config.go`), plus `.env` files (`GetEnvFilePaths`) | **Yes**: `settings` table + `YP_*` env vars |
| Auth | Cookie session store (`cookie.NewStore`, `web.go:230`), configurable max age, bcrypt passwords (`internal/util/crypto/crypto.go`), login rate limiter (`controller/login_limiter.go`), optional TOTP (`internal/util/totp`) | **Yes** (TOTP later) |
| API tokens | `ApiToken{Name, Token(SHA-256 hash, plaintext shown once), Scope, ExpiresAt}` (`model.go:186`), `Authorization: Bearer` (`controller/api.go:66`) | **Yes** |
| OpenAPI | `tools/openapigen` generates the schema; `npm run gen:api` builds the client | **Yes**: an OpenAPI file is the contract and the TS client is generated from it |
| i18n | `go-i18n` + JSON files per locale (`internal/web/translation/ru-RU.json`, `en-US.json` …), shared with the frontend build (`Dockerfile` copies translation into the frontend stage) | **Yes**: one set of JSON files used by Go and by vue-i18n |
| Logging | `op/go-logging` + `lumberjack` file rotation (`internal/logger/logger.go`), `XUI_LOG_LEVEL`, `XUI_LOG_FOLDER` | **Partly**: we use stdlib `log/slog` JSON + lumberjack rotation |
| Scheduling | `robfig/cron/v3` jobs in-process (`web.go`) | **Yes**: an in-process worker pool and cron for housekeeping |
| CLI | `main.go` subcommands `run`, `migrate`, `migrate-db`, `setting`, `cert` | **Yes**: `run`, `migrate`, `setting`, `user`, `backup`, `restore`, `verify` |
| Deploy | Multi-stage `Dockerfile` (node → go → alpine), `docker-compose.yml` with a volume for the DB, `install.sh`/`update.sh`, systemd units `x-ui.service.*` with hardening (`NoNewPrivileges`, `ProtectSystem=full`) | **Yes** |
| Backups | SQLite online backup helpers (`internal/database/backup*`, `dump_sqlite.go`) | **Yes** |
| Property tests | `pgregory.net/rapid` (`internal/sub/service_property_test.go`) | **Yes**: rapid for property tests |
| License | GPL-3.0 (`LICENSE`) | **We copy no code or assets, only patterns.** Risk R-01 in 09. |

**Principles adopted:**

* P1, single self-hosted binary with embedded UI and translations.
* P2, embedded database by default, with zero external services.
* P3, configuration through env vars plus a settings table, editable in the admin panel.
* P4, a minimal dependency set.
* P5, a simple admin panel: list, detail and wizard screens, no BI.
* P6, CLI subcommands for operations.
* P7, Docker and systemd delivery with install/update scripts.
* P8, a generated API contract shared by backend and frontend.

**Deviations (justified):**

| Deviation | Reason |
|---|---|
| D1: **LibreOffice headless** as an *optional* sidecar dependency, bundled in the Docker image | Independent formula recalculation is required (VR-071) and no Go library is an independent spreadsheet engine. When LibreOffice is absent, the system degrades to warning VR-070 and keeps the in-code reconciliation. |
| D2: **Vue 3** instead of React | Required by the brief. |
| D3: **Persistent job table** instead of only in-memory cron | Batches of thousands of objects must survive restarts (NFR-008). |
| D4: **Content-addressed blob store on disk** next to the DB | Uploaded exports, templates and generated reports are binary and immutable. Keeping them out of SQLite keeps backups incremental and the DB small. |
| D5: no Xray, node mesh or subscription server | Not relevant to the domain. |

## 3.2 Architecture decision records

| ADR | Decision | Alternatives rejected | Consequences |
|---|---|---|---|
| ADR-01 | Go ≥ 1.25 (match the current stable toolchain), Gin, GORM + SQLite (WAL) | Node backend (no single binary), Python (packaging) | One static-ish binary (CGO for sqlite). A pure-Go `modernc.org/sqlite` is allowed if CGO is not available. |
| ADR-02 | Excel I/O with `github.com/xuri/excelize/v2` (v2.11.x verified on the Go proxy) | `tealeg/xlsx` (weaker style/merge fidelity), generating XML by hand | Excelize preserves styles and merges on load/save and supports formulas and row insertion with merge adjustment. Fidelity is checked by VR-073. |
| ADR-03 | Three-layer pipeline: **source adapter → canonical model + validators → template profile renderer** | One-off mapping per template | New device = new adapter only. New layout = new profile only. |
| ADR-04 | **Semantic anchors**: profiles store label anchors, synonym sets, units, relative offsets and formula expressions over canonical channels, never absolute cell addresses. Addresses are *resolved at render time* from the template. | Address maps | Survives shifted, reordered and renamed layouts (robustness suite). |
| ADR-05 | **Clone-and-inject** generation: load the template workbook, keep only the sample sheet (renamed), write bound cells, regenerate formulas, clear unused rows | Building the workbook from scratch | Keeps formatting, merges, print setup and logos. |
| ADR-06 | **Decimal core arithmetic** (`github.com/shopspring/decimal`); values stored as decimal strings | float64 | Exact Σ and continuity (INC-22). |
| ADR-07 | **Reconciliation**: an independent calculator computes all bound outputs from canonical data. The generated workbook is recalculated with LibreOffice headless and the results are compared cell by cell. Fallback: excelize `CalcCellValue` (flagged VR-070, less independent). | Trusting the generator | Implements "fail loudly". |
| ADR-08 | Declarative **adapter descriptors** (JSON, schema in 06 §6.6) interpreted by a generic CSV/XLSX adapter, plus a Go `Adapter` interface for formats a descriptor cannot express | Go code per device only | New devices usually need no code change (NFR-012). |
| ADR-09 | Frontend: Vue 3 (Composition API, `<script setup lang="ts">`), Vite, Pinia, Vue Router, vue-i18n, Ant Design Vue 4, `openapi-typescript` + `openapi-fetch` for the typed client; Vitest + Vue Test Utils; Playwright E2E | Element Plus, Naive UI | Mirrors 3x-ui's Ant Design admin look. |
| ADR-10 | Records are **naive local timestamps** in the object's timezone; no UTC conversion | UTC storage | Device archives are local and have no offset. Avoids DST errors on midnight stamps. |

## 3.3 Context and container view

```mermaid
flowchart TB
  user([Operator / Admin browser]) -->|HTTPS| bin
  ext([Integration client]) -->|Bearer token| bin
  subgraph host[Host / container]
    bin[yourpipe binary\nGin HTTP + embedded Vue SPA\nworker pool + cron]
    db[(SQLite yp.db\nWAL)]
    blobs[(Blob store\ndata/blobs/sha256)]
    lo[[LibreOffice headless\noptional, pooled]]
    logs[(logs/ rotated JSON)]
    bin --> db
    bin --> blobs
    bin -->|soffice --convert-to| lo
    bin --> logs
  end
```

## 3.4 The pipeline

```mermaid
flowchart LR
  F[Export file\nCSV/XLSX/TXT] --> D[Decode\nencoding, BOM, EOL]
  D --> S{Adapter sniff\nscore each adapter}
  S -->|best ≥ 0.8| A[Adapter parse\ntitle, header, rows]
  S -->|tie / low| U[User picks adapter]
  A --> C[Canonical DailyRecords\n+ provenance]
  C --> V1[Import validators\nVR-001…030]
  V1 --> M[Match object by\nmodel+serial]
  M --> P[Period engine\nrule, trim, overlap, splits]
  P --> CH[Counter chain\nopening values, events]
  CH --> V2[Report validators\nVR-040…053]
  V2 --> R[Renderer\nprofile version → bindings]
  R --> X[Clone template\ninject values + formulas]
  X --> RC[Recalc LibreOffice\n+ independent calc]
  RC --> V3[Reconciliation\nVR-070…075]
  V3 --> O[Report version\nxlsx blob + results]
```

Layer contracts (Go interfaces, package `internal/...`):

```go
// adapter
type Adapter interface {
    ID() string                                   // "elf-daily-csv"
    Sniff(f DecodedFile) (score float64, why []string)
    Parse(ctx context.Context, f DecodedFile, opt ParseOptions) (*canonical.Archive, []validate.Result, error)
}
// canonical
type Archive struct {
    DeviceModel, DeviceSerial string        // may be empty → VR-007
    Records  []Record                       // sorted by Stamp
    Columns  []ColumnMapping                // header → channel/circuit/unit, with confidence
    Extra    []string                       // unmapped columns (VR-010)
}
type Record struct {
    Stamp    civil.DateTime                 // naive local, aligned
    Values   map[ChannelKey]decimal.Decimal // ChannelKey{Code, Circuit}
    Status   map[int][]string               // circuit → normalised codes
    Source   Provenance                     // file sha256 + row number + raw cells
}
// renderer
type Renderer interface {
    Render(ctx context.Context, in RenderInput) (*RenderOutput, error) // pure; no I/O except template blob read
}
```

## 3.5 Template learning and rendering

```mermaid
sequenceDiagram
  participant U as User (UI)
  participant API
  participant L as Learner
  participant G as Generator
  U->>API: POST /templates (xlsx)
  API->>L: detect regions(sample sheet)
  L-->>API: regions + proposed bindings + confidence + findings (VR-061…067)
  API-->>U: wizard: low-confidence bindings highlighted
  U->>API: PUT /profiles/{id}/draft (confirmations, overrides)
  API->>G: test-run(profile draft, sample sheet's own raw data)
  G-->>API: generated sheet + diff vs sample + reconciliation
  U->>API: POST /profiles/{id}/versions (activate)
```

**Region detection algorithm** (deterministic; all dictionaries live in `config/dictionaries/*.json` and are editable by admins):

1. **Normalise** every non-formula string cell: NFKC, lower-case, `ё→е`, the homoglyph fold (Latin `a c e o p x y t v m h k b` ↔ their Cyrillic look-alikes, folded to Latin), collapse whitespace and newlines, strip trailing `:`, and split the unit suffix after a comma (`"V1, м3"` → name `v1`, unit `м3`).
2. **Daily table header** = the row with the highest count of labels matching the *display dictionary* (`сутки`, `дата`, `t1`, `v1`, `м1`, `qот` …), with at least 5 matches. **Data rows** = the contiguous rows below the header whose first-column cell is a formula, date or number, up to the totals row. Their count is the *capacity*.
3. **Totals row** = the first row below the data rows with a label from the *totals dictionary* (`итого`, `всего`, `total`).
4. **Raw-data zone** = a maximal contiguous run of header cells, in any row from the daily header row upwards, whose labels match one adapter descriptor's header set at ≥ 70 %. Display-column formulas that reference this zone confirm it (+0.2 confidence).
5. **Summary block** = rows above the daily table containing a start/end/difference structure: a row with a date-typed cell, a following row whose formulas reference the totals row, and a label from the *difference dictionary* (`за период`). Counter columns are identified by the label in the summary header row (`м1, т`, `q, гкал`, `тш,ч` …) and by the formula `= start + <totals cell>`.
6. **Title fields**: a cell matching a month name (nominative or genitive, RU/EN) → `title.month`; `^\d{4}\s*г\.?$` → `title.year`; `договор\s*№` → `title.contract` (the value is either the rest of the same cell or the next non-empty cell to the right); `адрес:` → `title.address_line` template; `управляющая организация` → `title.organization`.
7. **Settings table** = a block between title and summary made of label rows followed by one numeric row. It is static by default.
8. **Signature block** = rows below the totals containing keywords from the *signature dictionary* (`представитель`, `инспектор`, `подпись`, `методик`). It is static.
9. **Foreign region** = any non-empty cell cluster not covered by steps 2–8 and not referenced by any formula (VR-064).

**Binding confidence** for a display column:
`conf = 0.40·label + 0.15·unit + 0.30·formula + 0.15·value`, where:

* `label` is 1.0 for an exact dictionary hit, 0.9 for a synonym, `1 − normalisedLevenshtein` for a fuzzy match, and 0 otherwise;
* `unit` is 1 if the unit matches, 0.5 if absent, 0 if it conflicts;
* `formula` is 1 if ≥ 90 % of data rows share one row-relative formula pattern that maps onto canonical channels through the raw zone, 0.5 for a constant column, and 0 otherwise;
* `value` is 1 if the cached values equal the expression evaluated over the raw data for ≥ 90 % of rows, and 0 otherwise.

Thresholds (settings `learn.auto_accept` = 0.85, `learn.min_propose` = 0.60): bindings ≥ 0.85 are accepted automatically; 0.60–0.85 must be confirmed (VR-060 until then); below 0.60 the column is left unbound and shown as "needs manual binding".

**Formula generation rules** (renderer):

* R1, **Row formulas** are rendered from the expression AST with row-relative references resolved against the *current* template positions. Example: expression `vol_supply_m3[c1] - vol_return_m3[c1]` with a raw zone renders as `=<col(V1 display)>{r}-<col(V2 display)>{r}`, or as raw-zone references when the profile chose `ref_mode = raw`.
* R2, **No raw zone** in the profile (`ref_mode = value`): write values, not formulas, into the data cells. Expression columns still get formulas over the other display cells in the same row.
* R3, **Unused rows** (capacity − n > 0): clear the value and formula of every cell in the data-row range, keep styles and merges, and set no number values. Policy `unused_rows` = `clear` (default) | `delete` (remove rows and shift up) | `hide` (clear + hidden).
* R4, **Overflow** (n > capacity): insert `n − capacity` rows after the last data row, copying the style, height and merges of the last data row. Then apply R1.
* R5, **Totals**: `=<AGG>(<col><first>:<col><last>)` over exactly the data rows, where AGG comes from the binding (`SUM`, `AVERAGE`, `MIN`, `MAX`, `NONE`). Nested aggregates are never produced. AVERAGE over a column that may contain "missing day" rows (FR-025 with policy `render_blank`) uses `AVERAGE` on blank cells, which Excel and LibreOffice ignore.
* R6, **Summary**: the opening cells get decimal constants. Closing = `=<opening cell>+<totals cell of the source column>`. Difference = `=<closing>-<opening>`. The start/end date cells get real dates.
* R7, **Date cells** get numeric date serials with the profile's number format (default `dd.mm.yyyy`). Text dates are never written (VR-074).
* R8, Every workbook gets `fullCalcOnLoad = 1`, so Excel recalculates on open. Cached values come from the LibreOffice pass (FR-058).

## 3.6 Module and package layout

```
yourpipe/
  cmd/yourpipe/main.go            # CLI: run|migrate|setting|user|backup|restore|verify
  api/openapi.yaml                # API contract (source of truth)
  config/                         # seed data (embedded): channels.json, status_codes.json,
                                  # dictionaries/*.json, adapters/elf-daily-csv.json
  internal/
    config/       # env + .env + defaults
    logger/       # slog JSON, lumberjack, PII redaction
    db/           # GORM open, migrations (versioned SQL), backup
    model/        # GORM entities (06 §6.4)
    blob/         # content-addressed store
    textio/       # decoding, dialect, number & date parsing, label normalisation
    canonical/    # Archive, Record, ChannelKey, derivations
    adapter/      # interface, registry, sniffing
      descriptor/ # generic descriptor-driven CSV/XLSX adapter
      elf/        # Elf specifics if a descriptor is insufficient (none in MVP)
    validate/     # rule engine + rules/VR-xxx.go + catalog.json
    period/       # rules, period computation, trimming, overlap, splits
    chain/        # opening/closing, events, rounding policy
    template/
      learn/      # region detection, binding proposals, scoring
      profile/    # schema, versioning, resolution object>group>default
    xlsx/
      formula/    # AST, expression parser, renderer to A1, evaluator (used only as the recalc fallback)
      render/     # clone & inject (excelize)
      inspect/    # structural diff (VR-073), text-date scan
    recalc/       # LibreOffice pool, excelize fallback
    reconcile/    # independent decimal calculator (calc.go) + compare recalculated vs independent
    report/       # lifecycle service, naming, journal workbook
    job/          # persistent queue, worker pool, batch orchestration
    auth/         # sessions, bcrypt, tokens, roles, CSRF
    audit/
    web/          # gin router, controllers, middleware, embed dist & translation
      translation/ru-RU.json en-US.json
  frontend/       # Vue 3 + TS + Vite → builds into internal/web/dist
  testdata/       # fixtures (07 §7)
  deploy/         # Dockerfile, docker-compose.yml, yourpipe.service, install.sh
```

Dependency rule (checked by `go-arch-lint` or an import test, TC-913): `textio` ← `canonical` ← `adapter` ← `validate` ← `period`/`chain` ← `template` ← `xlsx` ← `report` ← `job` ← `web`. The core packages (`canonical`, `validate`, `period`, `chain`, `xlsx/formula`) import no I/O packages.

## 3.7 Frontend build and serving

* `frontend/` has Vite 6+ with `vite.config.ts`, `build.outDir = ../internal/web/dist` and `base = './'` (the runtime base path is injected by the server as `<base href>`, setting `YP_BASE_PATH`).
* `npm run gen:api` runs `openapi-typescript ../api/openapi.yaml -o src/api/schema.d.ts`.
* `npm run build` runs `vue-tsc --noEmit && vite build`.
* Go embeds the output with `//go:embed all:dist` and `//go:embed translation/*`. The router serves `/assets/*` with immutable caching and `/api/v1/*` as JSON. Every other GET path returns `index.html` (SPA fallback).
* Development: `vite dev` proxies `/api` to `localhost:2096`.
* Translations: `internal/web/translation/*.json` are imported by vue-i18n at build time through a Vite alias, so there is one source of strings.
* Screens: Login; Objects (list/detail/edit, groups); Uploads (drop zone, results, inbox); Templates & Profiles (wizard: regions overlay on a rendered grid, binding table with confidence chips, test-run diff); Reports (by month board: objects × status; report detail with preview, validation panel, history, download); Batches; Settings; Users & Tokens; Audit.

## 3.8 Configuration

| Env var | Default | Meaning |
|---|---|---|
| `YP_PORT` | `2096` | HTTP port |
| `YP_LISTEN` | `0.0.0.0` | Bind address |
| `YP_BASE_PATH` | `/` | URL prefix |
| `YP_DATA_DIR` | `/var/lib/yourpipe` | DB, blobs, tmp |
| `YP_LOG_DIR` / `YP_LOG_LEVEL` | `/var/log/yourpipe` / `info` | Logging |
| `YP_SOFFICE` | auto-detect `soffice` on `PATH` | LibreOffice binary; `off` disables it |
| `YP_RECALC_WORKERS` | `min(4, NumCPU)` | Parallel LibreOffice processes |
| `YP_WORKERS` | `NumCPU` | Job workers |
| `YP_MAX_UPLOAD_MB` | `20` per file, `200` per zip | Upload limits |
| `YP_SESSION_SECRET_FILE` | `<data>/session.key` (generated) | Cookie signing key |
| `YP_TLS_CERT` / `YP_TLS_KEY` | empty | Optional TLS |

Precedence: env > `.env` file > `settings` table > built-in default. Changing a setting through the UI never overrides an env-pinned value; the UI shows it as locked (TC-416).

Runtime settings (in the `settings` table): `learn.auto_accept`, `learn.min_propose`, `recalc.required` (bool, default true), `recalc.tolerance_abs` (1e-9), `validation.*` (severity overrides, thresholds such as `imbalance_pct` = 2.0, `outlier_k` = 5, `temp_min` = 0, `temp_max` = 150), `period.default_rule` (shipped default: calendar month, `{anchor_day: 1, interval_end, end_month}`; the 23rd-to-22nd rule of the example customer is object/group configuration and appears only in fixtures), `report.naming_pattern` (shipped default `{MM}.{YY}{ suffix}`, a setting, not code), `retention.uploads_days` (0 = forever).

## 3.9 Security basics

* Passwords: bcrypt cost 12. Login rate limit: 5 failures per 15 min per IP+user, then exponential lockout.
* Sessions: cookie `yp_session`, HttpOnly, SameSite=Strict, Secure when TLS is on or behind `X-Forwarded-Proto=https`; idle timeout 60 min (setting).
* CSRF: a double-submit token header `X-CSRF-Token` on every non-GET session request. Bearer-token requests are exempt.
* Roles: `admin` (everything), `operator` (objects, uploads, reports, batches, profiles draft and confirm), `viewer` (read and download). Profile activation requires `admin` or an `operator` with `profiles.activate` permission (setting).
* API tokens: random 32 bytes, base62. Only the SHA-256 hash is stored and the plaintext is shown once. Scopes: `read`, `ingest`, `generate`, `admin`. Optional expiry.
* Uploads: extension and magic-byte allow-list (`.csv .txt .xlsx .xls .zip`). `.xlsm` and files with a `vbaProject.bin` part are rejected (VR-066). Zip limits: ≤ 1 000 entries, ≤ 200 MB uncompressed total, ratio ≤ 100, no path traversal. XML parsing uses excelize with entity expansion disabled.
* Headers: CSP `default-src 'self'`, `X-Content-Type-Options: nosniff`, `Referrer-Policy: same-origin`, HSTS when TLS is on.
* LibreOffice runs as the service user with `-env:UserInstallation=file://<tmp>/lo-<n>`, no network, a 60 s timeout and killed process groups.

## 3.10 Logging and observability

* `slog` JSON lines: `ts, level, msg, request_id, job_id, object_id, report_id, rule_id, duration_ms`. **No** addresses, organisation names, serials or file contents in logs. Serials are logged as `sha256(serial)[:8]` (NFR-006, TC-906).
* `/metrics` (Prometheus text, behind an admin token or `YP_METRICS_PUBLIC=false`): `yp_http_requests_total`, `yp_http_request_duration_seconds`, `yp_jobs_inflight`, `yp_job_duration_seconds{kind}`, `yp_recalc_duration_seconds`, `yp_validation_results_total{rule_id,severity}`, `yp_reports_generated_total{status}`.
* `/healthz` (process up) and `/readyz` (DB writable, blob dir writable, LibreOffice probe status) return 200 or 503 with a JSON body.
* Audit log in the DB for every state-changing request (FR-092).

## 3.11 Performance design

* Parsing streams line by line. Excelize is opened once per template and its parsed form is cached per profile version (in-memory LRU of 16).
* Batch = one parent job plus N child jobs (`generate_report`), run by `YP_WORKERS` goroutines. Recalculation is a separate queue limited by `YP_RECALC_WORKERS`. LibreOffice is invoked with several files per call (`soffice --convert-to xlsx a.xlsx b.xlsx …`, chunks of 20) to amortise start-up.
* SQLite: WAL, one writer connection, read pool. Records are inserted in transactions of 1 000 rows.

## 3.12 Deployment and backup

* **Docker**: a multi-stage `Dockerfile` (node:22 builds the frontend → golang builds the binary → `debian:stable-slim` runtime with `libreoffice-calc-nogui`, `fonts-dejavu` and `fonts-liberation`; Arial-metric-compatible Liberation fonts keep the column layout). Volume `/var/lib/yourpipe`. `docker-compose.yml` with healthcheck `/readyz`.
* **Bare metal**: `install.sh` downloads the release tarball, creates the user `yourpipe`, installs `/usr/local/yourpipe/yourpipe` and `/etc/systemd/system/yourpipe.service` (`NoNewPrivileges=yes`, `ProtectSystem=strict`, `ReadWritePaths=/var/lib/yourpipe /var/log/yourpipe`, `PrivateTmp=yes`), and enables it. LibreOffice is an optional `apt install`.
* **Backup**: `yourpipe backup --out FILE.tar.zst` runs the SQLite online backup API into a temp file plus a manifest of referenced blobs, then archives them. A nightly cron job (setting `backup.schedule`, default `03:17`) keeps the last 14 (`backup.keep`). `yourpipe restore FILE` must run with the service stopped; it verifies the sha256 of every blob before replacing. RPO ≤ 24 h by default, RTO ≤ 15 min for 10 GB (TC-909).
* Release artefacts: `linux-amd64` and `linux-arm64` tarballs and a Docker image. Windows (`windows-amd64` zip with a service wrapper) comes in a later phase.
