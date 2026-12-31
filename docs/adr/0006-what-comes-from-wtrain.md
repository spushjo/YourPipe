# ADR-0006: What is taken from WTrain, and what is not

Status: Accepted, amended by [ADR-0007](0007-users-and-organisations.md): there is no customer any more, read "organisation"

Date: 2026-12-26

## Context

The owner accepts a change to anything in WTrain only with proof that it is better. The way of working was changed when this repository was set up, and is what `.claude/` and `tools/kit/` hold. This ADR has what the architecture work found. WTrain's own ADRs are cited as `WTrain 0015`.

## Decision: changed, with the proof

| In WTrain | Here | Proof |
| --- | --- | --- |
| Layers: controller, service, model | modules | [ADR-0001](0001-one-program-made-of-modules.md) |
| One route file (`WTrain 0015`) | each module declares its routes; start-up joins them | 15 of 19 features edited the file; here 0 of 6 |
| One generated API description, one file of types, one of schemas | one of each per module | 14 to 15 of 48 features changed each of them |
| One translation file | one per module, `frontend/src/shared/i18n/ru/<module>.json`, and `common.json` | 25 of 48 features edited it |
| One router file and one file of query keys in the frontend | each page declares its route, each entity its keys | 11 of 48 features edited each |
| Gin | `net/http` | Gin compiles 19 modules of other people into the program, the standard library none; an empty server is 15.0 MB against 6.0 MB. Paths with `{id}` and methods are in the standard library, and Gin's binding would hide where a customer's id comes from |
| GORM | `pgx` and SQL | `slice_check.py tables` reads table names in SQL, and GORM derives them from Go types. The spike's queries use `distinct on`, `on conflict` and `for update skip locked`, which GORM passes through as text anyway. 6 modules instead of 10 |
| `google/uuid` and an own package for version 7 | `uuid` of the standard library, new in Go 1.27 | two packages less |
| The interface is built into the Go program | the proxy serves it as files | 8 of WTrain's make targets first need a placeholder page (`dist-stub`) so that Go compiles; and the proxy is where `/api/v1/ingestion/` is sent to another process later |
| Tests on SQLite files | tests on PostgreSQL, each with its own copy of a prepared database | isolation can only be tested where it is enforced; the spike's whole suite, every scenario in both layouts, takes about 3 s |

With central files, 3 of the 14 pairs of spike features from different modules conflicted, all in the API description or the translations. With files per module, none did.

## Decision: kept

- Hand-written, forward-only migrations (`WTrain 0004`), now per module.
- Ids chosen by the client and requests that may be repeated (`WTrain 0008`).
- Numbers checked against an answer key written separately (`WTrain 0012`).
- Routes declared in Go, from which the API description, the types and the Zod schemas are generated (`WTrain 0013`, `WTrain 0015`).
- TypeScript 6.0 instead of 7 (`WTrain 0014`). Tried again today: `vue-tsc` 3.4.5 stops with an error on TypeScript 7.1.2, and `typescript-eslint` 8.77.0 refuses to install beside it.
- Squash merges, Feature-Sliced Design, styles inside components, ESLint, black-box tests, the measured DTF look (`WTrain 0017`, `0019` to `0023`).
- The linter's ban on the clock in pure packages, now for `periods/calc`.

## Decision: left behind

SQLite, the single owner, the private base path and the installer (`WTrain 0003`, `0010`, `0016`), the offline queue (`WTrain 0007`), backups made by the program itself, and everything about training. The database is backed up with PostgreSQL's own means; [Backups and recovery](../spec/operations/recovery.md#backups) says how.

## Consequences

The first features copy WTrain's files at commit `7c264c8` and adapt them; [Repository](../spec/development/repository.md#what-the-first-features-take-from-wtrain) lists which. Whoever finds that another part of WTrain hinders brings a number, and a new ADR.

## What would make us think again

A stable `vue-tsc` for TypeScript 7: move, it is only a version. A need for something `net/http` lacks and more than one module wants.
