# ADR-003 (Q2): Row insertion vs. fixed capacity

Status: accepted. Context: capacity 34 rows vs. 31-day periods; overflow must not silently truncate an official report.
Options: (1) Fixed capacity + BLOCK — simple, but 40-row periods fail; (2) INSERT rows with shift rules — flexible, must define formula/merge shifting; (3) Continue on next sheet — pagination complexity, rejected for v1.
Decision: (2) with explicit shift rules (06b §3): insert above totals row; ranges ending at table last row extend; merges below shift down by N; print area extends. Default overflow BLOCK (safe); INSERT only when binding declares it. Underflow default `keep-template-formulas` (blank rows keep template formulas, matching legacy). Reversal cost: medium. Re-open only with new evidence from real >34-row periods.
Evidence: E4, E7; worked examples 28/31/40 rows in 06b.
