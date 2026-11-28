# Stack constraints (3x-ui recon)

Purpose: decide what to reuse/adapt/reject from the 3x-ui model. Audience: implementers. Status: verified. Dependencies: none.
Inputs to read: `_state/evidence.md` (E21–E29).

## Verified facts

| Item | 3x-ui reality (source) | Our decision | Reason |
|------|------------------------|--------------|--------|
| Language/runtime | Go 1.27, single binary, `embed.FS` frontend (go.mod, Dockerfile, CLAUDE.md) | **Adapt** | Same shape: Go service, single deployable, embedded Vue dist |
| DB | SQLite default (mattn/go-sqlite3, CGO) + PostgreSQL optional via `XUI_DB_TYPE/DSN` (go.mod, .env.example) | **Adapt** | Same: SQLite default, Postgres optional; CGO note for Windows (MinGW) |
| Frontend | React 19 + Ant Design 6 + Vite 8 (frontend/package.json) | **Reject** (stack) | C1 mandates Vue 3 + Tailwind; reuse only build/serve pattern (Vite build → embed) |
| Docker/compose | Multi-stage Dockerfile (node → go → alpine), compose with postgres profile (Dockerfile, docker-compose.yml) | **Adapt** | Same stages; add Windows native binary path (A7) |
| Install/update | install.sh (root, systemd), env-var config `XUI_*`, `/etc/default/x-ui` (.env.example, install.sh) | **Adapt** | Same: install/update scripts, systemd, env-var config; our prefix `YP_*` |
| Auth | Sessions + API tokens (scoped), CLI `-getApiToken` (main.go) | **Adapt** | Same: cookie sessions + scoped tokens; our scopes in 05 |
| OpenAPI | Generated via `tools/openapigen` → `frontend/public/openapi.json` (Makefile, tools/) | **Adapt** | Same: generate OpenAPI from Go handlers; ship draft in `schema/` |
| i18n | Key-based JSON `internal/web/translation/*.json`, i18next (translation/, go.mod) | **Adapt** | Same: key-based JSON, RU-first (C6) |
| PWA | `manifest.webmanifest` present (frontend/public/) | **Adapt** | Include manifest + icons; offline not required |
| Themes | Light/dark via media queries + CSS (media/ screenshots) | **Adapt** | CSS-variable tokens, light/dark (04) |
| Licence | GPL-3.0; "personal use only" (README.md, LICENSE) | **Risk R-1** | Patterns only, never code/assets (C2); our production guarantees (backups, audit, tests) designed by us |

## Where reality differs from C1/C2

- C1 (Vue+Tailwind) vs 3x-ui (React+AntD): we follow C1; only the ops/build pattern transfers.
- C2 lists "PWA, key-based i18n, light/dark themes" — all confirmed present (E26, E27).
- 3x-ui has no backup/audit/test guarantees for our domain — we design them (05, 13).

## Constraints for our build

- Go 1.27+; CGO SQLite needs C compiler (Windows: MinGW-w64 per CONTRIBUTING.md).
- Frontend build: Vite → `internal/web/dist/` → `embed.FS` (same as 3x-ui).
- Env config prefix `YP_*`; DB default SQLite, Postgres optional.
- OpenAPI generated, never hand-edited.
