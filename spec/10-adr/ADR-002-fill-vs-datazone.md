# ADR-002 (Q1): Fill print form directly vs. data zone + form formulas

Status: accepted. Context: reference sheets carry both print form and raw zone V:AF; form cells are formulas (`=V15` etc.).
Options: (1) Write to data zone, keep form formulas — preserves legacy formulas but perpetuates D3/D14 (truncated ranges, duplicated formulas) and couples output to raw-zone layout; (2) Fill print form directly with platform-computed values, keep unbound formulas — breaks duplication, fixes D3 via aggregates, keeps fidelity for unbound content; (3) Hybrid per-template — complexity, rejected.
Decision: (2) Fill directly. Answer-key bindings (Layout A/B) use platform-value aggregates; template formulas referencing bound cells are listed at import and preserved unless a binding says otherwise. Consequences: output values are platform-computed (auditable); form formulas that only mirror raw zone become redundant and are superseded by bindings. Reversal cost: medium (rebind to data zone). Re-open only if a supplier requires live formulas.
Evidence: E4–E7, bindings.heat-layout*.json.
