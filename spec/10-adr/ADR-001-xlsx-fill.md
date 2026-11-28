# ADR-001: xlsx fill approach — direct OOXML patching

Status: accepted. Context: C3 fidelity; spike shows openpyxl drops 73 drawing parts (E31).
Options: (1) Go load-and-save library — loses drawings, rejected; (2) Python sidecar (openpyxl) — same loss + ops cost, rejected; (3) JS library (SheetJS/ExcelJS) — no fidelity guarantees, rejected; (4) Direct OOXML patching in Go — preserves all unpatched parts byte-for-byte, accepted.
Decision: (4). Patch sheet XML for bound cells only; rezip; set `fullCalcOnLoad` so Excel recalculates. Consequences: fill engine must handle shared strings, inline strings, styles; golden proof verifies. Reversal cost: high (rewrite engine). Re-open only if a Go library proves byte-preserving on the stress suite.
Evidence: `09-research/xlsx-roundtrip-matrix.md`, E30–E32.
