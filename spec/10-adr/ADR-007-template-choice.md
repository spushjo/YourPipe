# ADR-007 (Q6): Several templates per object — explicit assignment

Status: accepted. Context: different suppliers need different forms for same data.
Options: (1) One template per object — too rigid; (2) Template per period (chosen at generation) — flexible, explicit; (3) Auto-select by supplier — magic, rejected.
Decision: (2). Object has a default template; each report pins a template version at generation time; user can override per report. Reversal cost: low. Re-open only with evidence of confusion.
Evidence: product brief (multiple formats).
