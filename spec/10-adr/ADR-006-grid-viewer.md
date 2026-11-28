# ADR-006 (Q5): In-browser grid viewer — read-only faithful render

Status: accepted. Context: F5 needs cell selection + binding badges; C8 forbids spreadsheet editing.
Options: (1) Full spreadsheet lib (Handsontable/AG Grid) — heavy, editing temptation; (2) Read-only canvas/DOM renderer from parsed sheet model — faithful enough, no editing; (3) No viewer (Excel-only) — blocks non-technical binding.
Decision: (2). Server parses sheet to a cell model (values, styles, merges, formats); client renders read-only grid with selection, range highlight, binding badges (kind + non-colour cues). Drawings/charts rendered as placeholders. Reversal cost: medium. Re-open only if fidelity proves insufficient.
Evidence: E20 (drawings exist), 04 §grid viewer.
