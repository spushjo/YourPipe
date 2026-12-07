# 06 — API contract and data model

## 6.1 Conventions

* Base path `/{YP_BASE_PATH}/api/v1`. JSON UTF-8. Every timestamp of a system event is RFC 3339 UTC. Record stamps and period boundaries are **naive local** `YYYY-MM-DDTHH:mm:ss` (ADR-10). Decimal values are JSON **strings** (`"35535.1"`) to avoid float loss (NFR-003).
* Authentication: session cookie with the `X-CSRF-Token` header, or `Authorization: Bearer <token>`.
* Pagination: `?page=1&page_size=50` (max 500). The response is `{items, page, page_size, total}`.
* Idempotency: `POST` endpoints that create jobs accept `Idempotency-Key` (24 h retention).
* The contract source of truth is `api/openapi.yaml` (OpenAPI 3.1). TC-424 validates every integration-test response against it.

## 6.2 Error model (RFC 9457 problem details)

```json
{
  "type": "https://yourpipe.local/errors/report.unacknowledged_warnings",
  "title": "Report has unacknowledged warnings",
  "status": 409,
  "code": "report.unacknowledged_warnings",
  "message_key": "err.report.unacknowledged_warnings",
  "detail": "2 warnings must be acknowledged",
  "request_id": "01JF7...",
  "errors": [
    {"rule_id": "VR-026", "severity": "warning", "location": {"report_id": 81, "stamp": "2026-10-26T00:00:00"}, "params": {"n": 1}}
  ]
}
```

| HTTP | `code` examples |
|---|---|
| 400 | `request.invalid_json`, `request.param_invalid` |
| 401 | `auth.required`, `auth.bad_credentials`, `auth.totp_required` |
| 403 | `auth.forbidden`, `auth.scope_missing` |
| 404 | `<entity>.not_found` |
| 409 | `object.code_conflict`, `object.serial_ambiguous`, `report.blocking_results`, `report.unacknowledged_warnings`, `report.not_editable`, `version.conflict`, `settings.env_pinned` |
| 413 / 415 | `upload.too_large`, `upload.unsupported_type` |
| 422 | `validation.failed` (with `errors[]`), `period.override_reason_required`, `validation.severity_locked`, `adapter.schema_invalid`, `profile.schema_invalid` |
| 429 | `auth.rate_limited` |
| 500 | `internal` (never includes stack traces; `request_id` for logs) |

## 6.3 Endpoints

| Method & path | Role / scope | Request | Response | Req. |
|---|---|---|---|---|
| POST `/auth/login` | public | `{username, password, totp?}` | 204 + cookie | FR-090 |
| POST `/auth/logout` | any | — | 204 | FR-090 |
| GET `/auth/me` | any | — | `{id, username, role, locale}` | FR-090 |
| GET/POST `/users`, PUT/DELETE `/users/{id}` | admin | `{username, password?, role, locale}` | User | FR-090 |
| GET/POST `/api-tokens`, DELETE `/api-tokens/{id}` | admin | `{name, scopes[], expires_at?}` | `{id, token(once)}` | FR-091 |
| GET/POST `/organizations` | operator | `{name, inn?}` | Organization | FR-001 |
| GET/POST `/groups`, GET/PUT/DELETE `/groups/{id}` | operator | `{name, profile_id?, period_rule?, validation_overrides?}` | Group | FR-002 |
| GET `/objects?query=&group_id=&active=` | viewer | — | page of Object | FR-001 |
| POST `/objects` | operator | ObjectInput | Object (201) | FR-001 |
| GET/PUT/DELETE `/objects/{id}` | viewer/operator/admin | ObjectInput | Object | FR-001 |
| POST `/objects/import` | admin | multipart `file` | `{created, errors[]}` | FR-004 |
| GET `/objects/{id}/devices` | viewer | — | DeviceAssignment[] | FR-017 |
| POST `/objects/{id}/events` | operator | ChainEventInput | ChainEvent | FR-027, FR-031, FR-032 |
| GET `/objects/{id}/events` | viewer | — | ChainEvent[] | FR-031 |
| GET `/objects/{id}/records?from=&to=&circuit=` | viewer | — | `{records[], conflicts[]}` | FR-020 |
| POST `/objects/{id}/records/conflicts/{cid}/resolve` | operator | `{chosen_upload_file_id}` | 204 | FR-021 |
| GET `/objects/{id}/periods?month=YYYY-MM` | viewer | — | Period[] (expected stamps, coverage, existing reports) | FR-022 |
| GET `/objects/{id}/reports` | viewer | — | ReportSummary[] (history) | FR-073 |
| GET `/objects/{id}/journal.xlsx` | viewer | — | xlsx stream | FR-050 |
| POST `/uploads` | operator / `ingest` | multipart `files[]` (csv, txt, xlsx, zip) | Upload with UploadFile[] | FR-010, FR-075 |
| GET `/uploads/{id}` | viewer | — | Upload | FR-075 |
| GET `/inbox` | viewer | — | UploadFile[] unmatched | FR-017 |
| POST `/upload-files/{id}/assign` | operator | `{object_id, adapter_id?, confirm_replacement?}` | UploadFile | FR-017 |
| GET `/adapters` / POST `/adapters` | viewer / admin | descriptor JSON | Adapter | FR-011, FR-018 |
| GET/POST/PUT `/status-codes` | viewer / admin | StatusCode | StatusCode | FR-083 |
| POST `/templates` | operator | multipart `file` | `{id, sheets[]}` | FR-040 |
| POST `/templates/{id}/learn` | operator | `{sheet}` | LearnResult (regions, bindings, findings) | FR-041–043 |
| POST `/profiles` | operator | `{name, scope, scope_id?, template_id, learn_result_id}` | Profile (draft) | FR-045 |
| GET/PUT `/profiles/{id}/draft` | operator | ProfileDocument | ProfileDocument + findings | FR-044 |
| POST `/profiles/{id}/test-run` | operator | — | `{diff[], reconciliation, preview}` | FR-046 |
| POST `/profiles/{id}/versions` | admin (or `profiles.activate`) | `{comment}` | ProfileVersion | FR-045 |
| GET `/profiles/{id}/versions/{n}` | viewer | — | ProfileVersion | FR-045 |
| GET `/profiles/{id}/export` / POST `/profiles/import` | admin | — / JSON | JSON / Profile | FR-047 |
| POST `/reports` | operator / `generate` | `{object_id, month, seq?, use_profile_version?, options}` | Report + version (202 with job id) | FR-050–061 |
| GET `/reports/{id}` | viewer | — | Report with versions | FR-070 |
| GET `/reports/{id}/versions/{n}/preview` | viewer | — | Preview | FR-071 |
| GET `/reports/{id}/versions/{n}/results` | viewer | — | ValidationResult[] | FR-080 |
| POST `/reports/{id}/versions/{n}/acknowledge` | operator | `{result_ids[] or "all_warnings", comment}` | 204 | FR-081 |
| POST `/reports/{id}/versions/{n}/finalize` | operator | — | Report | FR-070, FR-081 |
| POST `/reports/{id}/regenerate` | operator | `{reason, use_current_profile}` | new version (202) | FR-070, FR-076 |
| GET `/reports/{id}/versions/{n}/download` | viewer | — | xlsx (`<label>[_DRAFT].xlsx`) | FR-072 |
| POST `/batches` | operator / `generate` | `{month, object_ids[] or group_id or "all", options}` | Batch (202) | FR-074 |
| GET `/batches/{id}` | viewer | — | Batch with items and counts | FR-074 |
| POST `/batches/{id}/cancel` | operator | — | Batch | FR-074 |
| GET `/batches/{id}/download.zip` | viewer | — | zip | FR-072 |
| GET `/jobs/{id}` | viewer | — | Job | FR-074 |
| GET/PUT `/settings` | admin | `{key: value}` | Settings (with `locked_by_env`) | FR-093 |
| GET `/audit?entity=&actor=&from=&to=` | admin | — | page of AuditEntry | FR-092 |
| GET `/healthz`, `/readyz`, `/metrics` | public / public / admin token | — | — | NFR-007 |

### 6.3.1 Key schemas (abridged; full definitions in `api/openapi.yaml`)

```yaml
ObjectInput:
  code: string (1..64, unique)
  organization_id: integer
  group_id: integer|null
  address: string (1..500)
  contract_number: string|null
  responsible_person: string|null
  timezone: string (IANA) = settings.default_timezone
  device: {model: string, serial: string, valid_from: localdatetime}   # create only
  period_rule: PeriodRule|null
  profile_id: integer|null
PeriodRule:
  anchor_day: integer 1..28 | "last"
  stamp_semantics: interval_end|interval_start
  label_rule: end_month|start_month
  allow_partial: boolean = true
ChainEventInput:
  type: reset|replacement|split|opening_override|boundary_override
  effective_stamp: localdatetime
  reason: string (min 5)
  new_serial: string            # replacement
  openings: {<counter_key>: decimal-string}   # reset/replacement/override
  period: {month: YYYY-MM, seq: int, start_stamp?: ldt, end_stamp?: ldt}   # boundary_override
UploadFile:
  id, sha256, filename, size, duplicate: bool
  adapter: {id, score, candidates[{id, score}]}
  decoding: {encoding, bom, delimiter, decimal, date_format}
  device: {model, serial, source: title|metadata|filename|none}
  match: {status: matched|inbox|ambiguous, object_id?}
  records: {count, first_stamp, last_stamp, extra_columns[]}
  results: {blocking, warning, info}
LearnResult:
  id, template_id, sheet
  regions: [{kind: title|settings|summary|daily_header|data_rows|raw_zone|totals|signature|foreign,
             anchor: {label, row_offset, col_offset}, resolved_range: "B13:U13", capacity?}]
  bindings: [Binding & {confidence: 0..1, evidence: {label, unit, formula, value}}]
  findings: ValidationResult[]
Preview:
  label, period: {start_display, end_display, stamps[]}
  summary: [{counter, opening, closing, difference, carry_rounding?, event?}]
  rows: [{stamp, display_date, cells: {<binding_id>: decimal-string|null}, status_codes[], flags[]}]
  totals: {<binding_id>: decimal-string}
ValidationResult:
  id, rule_id, severity: blocking|warning|info, message (localised), message_key, params{}
  location: {upload_file_id?, row?, stamp?, report_version_id?, binding_id?, cell_role?}
  acknowledged: {by, at, comment}|null
Batch:
  id, month, status: queued|running|completed|completed_with_issues|cancelled|failed
  counts: {total, final_ready, draft_warnings, blocked, failed}
  items: [{object_id, status, report_id?, rule_ids[], error_code?}]
```

`resolved_range` is informational, computed from anchors at learn time for the UI overlay. It is never stored as a binding key.

## 6.4 Data model (SQLite DDL, logical; migrations in `internal/db/migrations/NNNN_*.sql`)

| Table | Columns (type) | Keys and indexes |
|---|---|---|
| `users` | id PK, username TEXT, password_hash TEXT, role TEXT CHECK(role IN ('admin','operator','viewer')), locale TEXT, totp_secret TEXT NULL, created_at, disabled BOOL | UNIQUE(username) |
| `api_tokens` | id PK, name, token_sha256 CHAR(64), scopes TEXT(json), expires_at NULL, created_by FK users, enabled | UNIQUE(name), INDEX(token_sha256) |
| `settings` | key PK TEXT, value TEXT, updated_by, updated_at | — |
| `audit_log` | id PK, ts, actor_type, actor_id, action, entity, entity_id, before_hash, after_hash, details JSON, request_id | INDEX(entity, entity_id), INDEX(ts) |
| `organizations` | id PK, name, inn NULL | UNIQUE(name) |
| `object_groups` | id PK, name, profile_id NULL FK, period_rule JSON NULL, validation_overrides JSON NULL | UNIQUE(name) |
| `objects` | id PK, code, organization_id FK, group_id FK NULL, address, contract_number NULL, responsible_person NULL, timezone, period_rule JSON NULL, profile_id FK NULL, active, created_at, updated_at | UNIQUE(code), INDEX(group_id) |
| `devices` | id PK, model_norm, serial, adapter_id NULL | UNIQUE(model_norm, serial) |
| `device_assignments` | id PK, object_id FK, device_id FK, valid_from LDT, valid_to LDT NULL | INDEX(device_id, valid_from), INDEX(object_id); overlap checked in service + trigger |
| `blobs` | sha256 PK, size, mime, created_at, ref_count | — |
| `uploads` | id PK, created_by, created_at, file_count | — |
| `upload_files` | id PK, upload_id FK, blob_sha256 FK, filename, adapter_id, decoding JSON, device_model, device_serial, object_id NULL, match_status, record_count, first_stamp, last_stamp, status | INDEX(blob_sha256), INDEX(object_id), INDEX(match_status) |
| `records` | id PK, device_id FK, stamp LDT, upload_file_id FK, source_row INT, status JSON, is_active BOOL | UNIQUE(device_id, stamp, upload_file_id), INDEX(device_id, stamp, is_active) |
| `record_values` | record_id FK, channel TEXT, circuit INT, value TEXT(decimal), raw TEXT | PK(record_id, channel, circuit) |
| `record_conflicts` | id PK, device_id, stamp, candidate_record_ids JSON, resolved_record_id NULL, resolved_by, resolved_at | UNIQUE(device_id, stamp) WHERE resolved_record_id IS NULL |
| `channels` | code PK, unit, kind, default_agg, cumulative BOOL | — |
| `status_codes` | id PK, adapter_id, code_norm, code_display, class, affects_totals, description_ru, description_en | UNIQUE(adapter_id, code_norm) |
| `adapters` | id PK TEXT, version, descriptor JSON, source ('builtin','file','api'), enabled | — |
| `templates` | id PK, blob_sha256 FK, filename, sheets JSON, uploaded_by, created_at | — |
| `learn_results` | id PK, template_id FK, sheet, result JSON, created_at | — |
| `profiles` | id PK, name, scope ('object','group','default'), scope_id NULL, template_id FK, draft JSON, draft_updated_at | UNIQUE(scope, scope_id, name) |
| `profile_versions` | id PK, profile_id FK, n INT, document JSON, sha256, template_blob_sha256, status ('active','retired'), activated_by, activated_at, comment | UNIQUE(profile_id, n) |
| `chain_events` | id PK, object_id FK, type, effective_stamp LDT, payload JSON, reason, created_by, created_at, revoked_at NULL | INDEX(object_id, effective_stamp) |
| `periods` | id PK, object_id FK, billing_month CHAR(7), seq, start_stamp, end_stamp, boundary_source, label | UNIQUE(object_id, billing_month, seq) |
| `reports` | id PK, object_id FK, period_id FK, current_version INT, status, origin ('generated','imported') | UNIQUE(period_id) |
| `report_versions` | id PK, report_id FK, n, status ('draft','validated','final','superseded','stale'), profile_version_id FK, generator_version, input_hash, content_hash, opening JSON, closing JSON, totals JSON, output_blob NULL, recalc ('libreoffice','fallback','none'), created_by, created_at, finalized_by, finalized_at, supersedes_id NULL, reason | UNIQUE(report_id, n), INDEX(status) |
| `report_records` | report_version_id FK, record_id FK | PK(report_version_id, record_id) |
| `validation_results` | id PK, scope, scope_id, rule_id, severity, params JSON, location JSON, ack_by NULL, ack_at NULL, ack_comment NULL, created_at | INDEX(scope, scope_id), INDEX(rule_id) |
| `batches` | id PK, month, selector JSON, status, options JSON, created_by, created_at, finished_at | — |
| `batch_items` | id PK, batch_id FK, object_id FK, status, report_id NULL, rule_ids JSON, error_code NULL, attempts | UNIQUE(batch_id, object_id) |
| `jobs` | id PK, kind, payload JSON, status ('queued','running','done','failed','cancelled'), priority, attempts, max_attempts (3), locked_by NULL, locked_until NULL, heartbeat_at, idempotency_key NULL, result JSON, created_at | INDEX(status, priority, created_at), UNIQUE(idempotency_key) |

`input_hash` = SHA-256 of the canonical JSON of {record ids + values, opening values, object fields used by bindings, profile version sha256, generator version}. It is used for idempotency (FR-061) and staleness detection.

## 6.5 Template profile document (JSON Schema summary, `profile.schema.json`)

```json
{
  "schema_version": 1,
  "sample_sheet": "10.26 2",
  "anchors": {
    "daily_header": {"labels": ["сутки", "дата"], "min_matches": 5, "dictionary": "display"},
    "totals":       {"labels": ["итого", "всего"], "search": "below:data_rows"},
    "summary":      {"diff_label": ["за период"], "search": "above:daily_header"},
    "raw_zone":     {"adapter": "elf-daily-csv", "min_header_match": 0.7, "search": "row:daily_header"}
  },
  "data_rows": {"capacity_from": "template", "unused_rows": "clear", "overflow": "insert"},
  "columns": [
    {"id": "date",      "anchor": {"label": "сутки"},  "bind": {"type": "period_field", "field": "row_date"}, "number_format": "dd.mm.yyyy"},
    {"id": "t_sh",      "anchor": {"label": "тш", "unit": "ч"}, "bind": {"type": "channel", "channel": "uptime_h", "circuit": 1}, "agg": "SUM"},
    {"id": "v1",        "anchor": {"label": "v1", "unit": "м3"}, "bind": {"type": "channel", "channel": "vol_supply_m3", "circuit": 1}, "agg": "NONE"},
    {"id": "imbalance", "anchor": {"label": "погрешность расходомеров"}, "bind": {"type": "expression", "expr": "col(v1) - col(v2)"}, "agg": "AVERAGE"},
    {"id": "t_i",       "anchor": {"label": "ти", "unit": "ч"}, "bind": {"type": "constant", "value": "0"}, "agg": "CONSTANT"}
  ],
  "summary_counters": [
    {"id": "m1", "anchor": {"label": "м1", "unit": "т"}, "source_column": "m1", "carry_decimals": null},
    {"id": "t_sh", "anchor": {"label": "тш", "unit": "ч"}, "source_column": "t_sh", "carry_decimals": 0, "carry_rounding": "half_up"}
  ],
  "summary_dates": {"start": {"anchor_row": "start"}, "end": {"anchor_row": "end"}},
  "title_fields": [
    {"id": "month", "detect": "month_name", "bind": {"type": "period_field", "field": "month_name", "case": "nominative", "lang": "ru"}},
    {"id": "year", "detect": "year_regex", "bind": {"type": "period_field", "field": "year", "format": "{YYYY} г."}},
    {"id": "contract", "detect": "contract_label", "bind": {"type": "object_field", "field": "contract_number", "format": "Договор № {value}"}},
    {"id": "address_line", "detect": "address_label", "bind": {"type": "template_string", "value": "Адрес: {address} … Тепловычислитель: {device_model} №{device_serial}"}}
  ],
  "static_regions": ["settings", "signature"],
  "foreign_regions": [{"anchor": {"relative_to": "raw_zone", "col_offset": 16}, "policy": "clear"}],
  "options": {"ref_mode": "raw", "date_format": "dd.mm.yyyy", "full_calc_on_load": true}
}
```

The schema forbids absolute A1 addresses in `anchor` objects. A `$ref`-style lint rejects any property matching `^[A-Z]{1,3}[0-9]{1,7}$` (TC-219). Expressions use the grammar `expr := term (('+'|'-') term)*; term := factor (('*'|'/') factor)*; factor := number | col(id) | ch(channel[,circuit]) | '(' expr ')'`.

## 6.6 Adapter descriptor (JSON) and the Elf instance

```json
{
  "id": "elf-daily-csv",
  "version": 1,
  "formats": ["csv", "xlsx"],
  "sniff": {
    "title_regex": "^Архив прибора:\\s*(?<model>[^()]+?)\\s*\\((?<serial>\\d+)\\)\\.\\s*Посуточный архив",
    "header_required_ratio": 0.8
  },
  "title": {"line": 1, "optional": true},
  "filename_serial_regex": "(?<serial>\\d{6,10})",
  "header": {
    "search_rows": 20,
    "columns": [
      {"synonyms": ["дата", "date", "время"], "channel": "stamp"},
      {"synonyms": ["причина ненаработки", "нс код"], "channel": "status_codes", "circuit_from_suffix": true},
      {"synonyms": ["наработка", "tраб", "траб", "время работы"], "channel": "uptime_h", "unit": "h", "circuit_from_suffix": true},
      {"synonyms": ["q1_под", "q1", "q"], "channel": "heat_gcal", "unit": "Gcal"},
      {"synonyms": ["v1_под", "v1"], "channel": "vol_supply_m3", "unit": "m3"},
      {"synonyms": ["v1_обр", "v2"], "channel": "vol_return_m3", "unit": "m3"},
      {"synonyms": ["t1_под", "t1"], "channel": "temp_supply_c", "unit": "C"},
      {"synonyms": ["t1_обр", "t2"], "channel": "temp_return_c", "unit": "C"},
      {"synonyms": ["td", "dt"], "channel": "temp_delta_c", "unit": "C"},
      {"synonyms": ["vc"], "channel": "aux_volume_m3", "unit": "m3"}
    ],
    "circuit_suffix_regex": "_(?<circuit>\\d)$"
  },
  "dialect": {"delimiter": "auto", "decimal": "auto", "encoding": "auto"},
  "dates": {"formats": ["M/D/YYYY H:mm", "D.M.YYYY H:mm:ss", "D.M.YYYY H:mm", "YYYY-MM-DD HH:mm:ss"], "interval_hours": 24, "align_tolerance_s": 59},
  "status": {"separator": ";", "ok_tokens": ["ok"]},
  "required": ["stamp", "uptime_h", "heat_gcal", "vol_supply_m3", "vol_return_m3", "temp_supply_c", "temp_return_c"]
}
```

Synonyms are compared after the label normalisation of 03 §3.5. The descriptor JSON Schema (`adapter.schema.json`) is versioned. Unknown properties are rejected (TC-028).

## 6.7 Blob store

Blobs are stored at `<data>/blobs/<aa>/<bb>/<sha256>`, written to `tmp/` then renamed. They are referenced by `blobs.ref_count`. Garbage collection runs weekly for blobs with `ref_count = 0` that are older than 7 days. Upload retention follows `retention.uploads_days`, but blobs referenced by a Final report version are never deleted.
