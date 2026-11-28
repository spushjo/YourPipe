# Assumptions log

| # | Assumption | Default adopted | Cost to reverse |
|---|-----------|----------------|-----------------|
| A1 | Daily archive leaves calculator as .xlsx/.csv or clipboard grid | Pluggable parser registry; .xlsx/.csv upload + paste supported | Medium: add parser, no schema change |
| A2 | Scale ≤50 objects, ≤10 users, single tenant | Multi-object, single-tenant SQLite | Low: PostgreSQL via same migrations |
| A3 | М1/М2 hold V1/V2 volumes (D10) | Replicate legacy mapping behind `legacy_mass_equals_volume` flag; UI surfaces it | Low: flip flag, rebind |
| A4 | Period start day 23, splits user-declared | Per-object `period_start_day` default 23; splits are events, auto-suggested | Low: change setting |
| A5 | Calc schemes: heating-only in v1 | Heating profile only; DHW/make-up are stub profiles with defined interface | Medium: add profile |
| A6 | Contract no./responsible/signatories are object settings | Object settings with per-report override | Low |
| A7 | Hosting Linux VPS + Windows office PC | Docker + native binary both supported | Medium: second packaging path |
| A8 | Issued reports immutable snapshot + hash | Kept until admin deletes | Low |
| A9 | Vc and _2 columns unknown | Import+store, do not render; open question OQ-1 | Low: bind later |
| A10 | ≥3 other report formats exist | Design for vertical/horizontal tables, multi-region, multi-sheet; synthetic fixtures F-1..F-3 until samples arrive | Medium: new bindings, no engine change |
| A11 | Same dataset, different layouts is primary case | Custom fields: extension point only | Medium |
| A12 | Template formulas preserved; ranges adjusted only when binding says so | List every formula referencing a bound cell at import | Low |
| A13 | Template editors: Admin + Template editor role | Reports pin template version | Low |
| A14 | 3x-ui patterns reusable (GPL-3.0, personal use) | Patterns only, no code/assets; risk R-1 recorded | High if violated: rewrite |
| A15 | Tailwind major is v4 (verify at build time) | CSS-variable tokens mapped into Tailwind theme | Low |
