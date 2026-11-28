# Constitution (non-negotiable, ≤25 lines)

1. Excel designs how a report looks; the platform binds, validates, generates, archives. Layouts are user data, never code.
2. Template fidelity: every unbound byte of an imported template survives generation unchanged (C3).
3. Templates are data, not code: no macros, no user scripts; expressions are small, deterministic, side-effect-free (C8).
4. Every fact is grounded: workbook cell address or repo file path recorded in `_state/evidence.md`; ungrounded claims are bugs.
5. Contracts over internals: specify data, interfaces, rules, states, examples; leave internal structure to implementers.
6. Every defect D1–D14 maps to a prevention or a named validation rule; every rule has triggering + non-triggering examples.
7. Every requirement is EARS with an ID and a concrete input→output example; no TBD without a default and owner.
8. Spec in English; UI strings Russian-first as i18n keys with Russian text written out (C6).
9. Synthetic PII only in specs/examples; real PII from B1/B3/signature block never copied (C5).
10. Self-hosted, private, no mandatory SaaS; data stays on host (C5).
11. 3x-ui is pattern reference only (GPL-3.0, personal use): never copy code/assets; record risk (C2).
12. Output opens in Excel 2016+ and LibreOffice without repair; no macros; RU locale dd.mm.yyyy, decimal comma (C4).
13. Scope discipline: every feature traces to a user need or a defect (C7); out-of-scope stays out.
14. Prefer computable checks (lint, golden diff) over author judgement; scripts are not lenient.
15. State lives on disk in `spec/_state/`; context resets must not lose progress.
16. Test-first where wrong output = wrong official report; never as ritual (see 13).
17. One term per concept (glossary); Russian domain terms kept with English gloss.
18. Auto-suggestions are never applied silently; a wrong binding must be hard to make.
19. Commit to decisions via ADR; reopen only with new evidence.
20. If an implementer would have to guess, the spec is not finished.
