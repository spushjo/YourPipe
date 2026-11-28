# ADR-005 (Q4): Expression language — minimal, deterministic

Status: accepted. Context: derived bindings need `opening + total`; C8 forbids user scripts.
Options: (1) None (only field/table/aggregate) — cannot express closing counters; (2) Full formula language (CEL/Starlark) — powerful, audit burden; (3) Minimal arithmetic + `agg()` + field refs, no functions/loops/IO — sufficient, auditable.
Decision: (3). Grammar in 06 §expressions; units checked; division by zero → validation error. Reversal cost: low (extend grammar). Re-open only if a real template needs more.
Evidence: E6 (closing = opening + total).
