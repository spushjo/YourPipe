# 13 — Development method

Purpose: prescribe how implementers work (test-first where it pays). Audience: all implementers. Status: drafted. Dependencies: none.
Inputs to read: none.

## Principle

Test-first where wrong output = wrong official report; never as ritual.

| Area | Approach |
|------|----------|
| Calc engine, chain invariants, normalisers, validators, binding resolver, fill engine, expression evaluator, import lint | Test-first (red→green→refactor), table-driven + property-based |
| API contracts (authz, errors, idempotency) | Test-first at contract level, generated from OpenAPI |
| xlsx adapter | Fidelity suite from Phase 1C first, then contract tests |
| Vue components with real logic (grid selection, inspector, inline-edit table) | Test alongside; assert behaviour, not markup |
| DB migrations | One up/down + data-preservation test each |
| Trivial CRUD, glue, markup, third-party behaviour | No dedicated tests |

## Targets

Shape ≈70% unit/property, 20% integration (real temp SQLite; PostgreSQL nightly), 10% E2E. Core suite <10 s locally, CI <10 min. Golden tests compare workbooks structurally, not byte-wise. Visual regression nightly only. Property tests: chain invariants, fill invariants (unbound cells never change for any row count), parsing round-trips. Mutation testing only on calc engine + validators, periodically. Coverage is a signal, no quota. Each requirement's example becomes a test naming its REQ ID. No skipped tests at merge. Spikes discarded without tests.

## E2E (≤5 journeys)

F2 happy path; F2 blocked→fix→generate; F5 bind→test fill→publish; F4 backfill; install/upgrade smoke.

## Definition of done per slice

Test list implemented red→green→refactored; golden diffs pass; docs updated.

## CI stages

lint (go + fe) → unit/property → integration (SQLite) → golden → E2E (nightly full). Fixture policy: synthetic PII only; real-workbook extracts kept in `tests/fixtures/` with PII redacted. Flake policy: quarantine + fix within 1 week; no retries to green.
