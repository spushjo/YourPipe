# 05 — Technical architecture

Purpose: stack, modules, data model, API, jobs, lifecycle, security, ops. Audience: backend implementers. Status: drafted. Dependencies: `02-domain-model`, `06-template-builder-spec`.
Inputs to read: `02-domain-model.md`, `06-template-builder-spec.md`, `09-research/stack-constraints.md`.

## 1. Stack (from stack-constraints + ADRs)

Go 1.27 + Gin + GORM; SQLite default (CGO) + PostgreSQL optional; Vue 3 (Composition API, `<script setup>`, TS) + Tailwind; Vite build → `internal/web/dist/` → `embed.FS`; Docker + compose; systemd; env-var config `YP_*`; OpenAPI generated via `tools/openapigen`; key-based i18n JSON; PWA manifest. xlsx via OOXML patching (ADR-001). Reka UI + vee-validate/zod + Pinia + vue-i18n (ADR-008).

## 2. Module layout

`internal/{config,database,web,fill,import,validate,events,templates,auth,backup}`. Fill engine is pure (no DB); import/validate are pure; web is thin.

## 3. Data model (every table)

```sql
object(id uuid pk, name text not null, address text, phone text, responsible text,
  contract_no text, period_start_day int not null default 23,
  legacy_mass_equals_volume bool not null default true, created_at timestamptz not null)
device(id uuid pk, object_id fk not null, model text not null, serial text not null,
  installed_at date, retired_at date, is_current bool not null default false)
period(id uuid pk, object_id fk not null, start_date date not null, end_date date not null,
  opening_counters json not null, closing_counters json not null, status text not null,
  template_version_id fk, created_at timestamptz not null)
  constraints: end_date > start_date; no overlap per object (trigger); index (object_id, start_date)
daily_row(id uuid pk, period_id fk not null, date date not null, hours numeric, v1 numeric, v2 numeric,
  m1 numeric, m2 numeric, t1 numeric, t2 numeric, q numeric, reason text, raw json,
  unique(period_id, date))
event(id uuid pk, object_id fk not null, type text not null, date date not null, payload json not null,
  actor text not null, created_at timestamptz not null)
template(id uuid pk, name text not null, created_by text not null, created_at timestamptz not null)
template_version(id uuid pk, template_id fk not null, version int not null, asset_hash text not null,
  bindings_json json not null, status text not null, published_at timestamptz, published_by text,
  unique(template_id, version))
report(id uuid pk, period_id fk not null, template_version_id fk not null, status text not null,
  snapshot_hash text, fill_report json, created_at timestamptz not null, created_by text not null)
user(id uuid pk, email text unique not null, password_hash text not null, created_at timestamptz not null)
user_role(user_id fk, role text, pk(user_id, role))
api_token(id uuid pk, user_id fk not null, name text not null, token_hash text not null,
  scopes text not null, created_at timestamptz not null, revoked_at timestamptz)
audit_log(id uuid pk, actor text not null, action text not null, entity text not null,
  entity_id text, payload json, created_at timestamptz not null)
```

Migrations: GORM AutoMigrate + hand-written up/down per change; each with data-preservation test (13).

## 4. API (endpoint table)

| Method + path | Scope | Request → Response | Errors (code|HTTP|when|RU key) |
|---------------|-------|--------------------|------------------------------|
| POST /api/v1/periods | period:write | {objectId, startDate, endDate} → 201 {periodId} | period_overlap|409|overlap|err.period_overlap |
| POST /api/v1/periods/{id}/import | period:write | multipart file → 202 {jobId} | invalid_date|422|bad row|err.invalid_date |
| POST /api/v1/periods/{id}/validate | report:validate | {} → 200 {results[]} | — |
| POST /api/v1/periods/{id}/reports | report:generate | {templateVersionId, options} → 201 {reportId, status:queued} | table_overflow|422|overflow|err.table_overflow |
| GET /api/v1/reports/{id}/download | report:download | — → file | not_found|404|missing|err.not_found |
| POST /api/v1/templates | template:write | multipart + bindings → 201 {versionId} | macro_rejected|422|.xlsm|err.macro_rejected |
| POST /api/v1/templates/{id}/publish | template:publish | {} → 200 | binding_overlap|422|overlap|err.binding_overlap |

Pagination: cursor `?after=` + `limit` (default 50). Idempotency: `Idempotency-Key` header on POST reports; same key → same reportId.

REQ-API-001 When POST /api/v1/periods/{id}/reports is called with a repeated Idempotency-Key, the system shall return the same reportId. Example: same key twice → same UUID, one report.

OpenAPI draft: `schema/openapi.yaml` (generated, never hand-edited).

## 5. Background jobs + status

Generation + backfill are async jobs (in-process queue, status via polling `GET /api/v1/jobs/{id}`). No external broker (single host).

## 6. Report lifecycle

Draft → Validated → Generated → Submitted → Superseded. Transitions: validate (Operator), generate (Operator), submit (Approver), supersede (system on re-issue). Generated+ snapshots immutable (hash).

REQ-API-002 When a report is Generated, the system shall freeze its snapshot and hash. Example: generate → status Generated, snapshot_hash set, edits blocked.

## 7. Security

Upload hardening (size ≤50 MB, ZIP ratio ≤100×, XXE off, .xlsm reject); formula-injection neutralisation (06b); RBAC (Admin/Operator/Approver/Template editor); audit log append-only; PII minimised (synthetic in specs); secrets via env (`YP_*`), never in repo.

## 8. Ops

Install/update scripts (Linux + Windows native); systemd unit; backup/restore (SQLite file + assets + bindings JSON, versioned); env-var reference (`YP_PORT`, `YP_DB_TYPE`, `YP_DB_DSN`, `YP_DB_FOLDER`, `YP_DEBUG`); logging (structured, `YP_LOG_LEVEL`).

## 9. Testing pointer

See `13-development-method.md`.
