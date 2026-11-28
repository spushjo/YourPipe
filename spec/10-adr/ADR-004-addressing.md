# ADR-004 (Q3): Binding addressing + migration

Status: accepted. Context: edited templates re-imported with shifted rows must not silently mis-bind.
Options: (1) A1 only — breaks on row shifts; (2) Named ranges only — requires template authoring discipline; (3) A1 + anchor fallback (nearest labelled cell) with explicit migration diff — robust, more work.
Decision: (3). Primary address A1; migration matches by (sheet, anchor text, style fingerprint) and produces a diff for confirmation; never auto-applies. Named ranges supported as alternative address. Reversal cost: low. Re-open only if migration diff proves unusable in F5 testing.
Evidence: 06 §migration.
