# xlsx round-trip matrix (fidelity spike)

Purpose: decide how templates are filled. Audience: implementers. Status: verified. Dependencies: none.
Inputs to read: `_state/evidence.md` (E30–E32).

## Method

Stress workbook (merged cells, formats, formulas, CF, DV, defined names, freeze, hidden rows/cols, comments, images) + reference sheet 10.25, each passed through load → set cells → save with openpyxl 3.1.5. OOXML parts diffed by ZIP namelist.

## Result (openpyxl)

| Feature | Preserved / degraded / lost |
|---------|------------------------------|
| Cell values, formulas, number formats, fonts, fills, borders | Preserved |
| Merged cells (79), column widths, row heights, freeze panes | Preserved |
| Conditional formatting, data validation, defined names | Preserved |
| Hidden rows/columns, comments, images (new) | Preserved |
| Drawings (73 text-box parts incl. OMML `𝑄`) | **Lost** (all 73 `xl/drawings/*` dropped) |
| Printer settings (73 `.bin`) | Lost |
| `calcChain.xml`, `sharedStrings.xml` | Lost/rewritten (harmless; Excel rebuilds) |
| Sheet rels to drawings/printerSettings | Lost (consequence of above) |

Reference: 302 → 81 ZIP parts. Cell-level fidelity is perfect; package-level fidelity is not.

## Decision (ADR-001)

**Direct OOXML patching in Go** (unzip → patch sheet XML for bound cells only → rezip), preserving every unpatched part byte-for-byte. Rationale: C3 (everything unbound survives) is impossible with a load-and-save library that drops drawings. openpyxl (Python sidecar) and Go load-and-save libraries share the same loss profile; JS libraries are worse (no fidelity guarantees). OOXML patching is more work but is the only approach meeting C3 + C4 (no repair prompt).

## Import lint must warn about (consequence)

- Templates with drawings/charts/images: preserved by patching, but grid viewer renders them as placeholders (Q5).
- External links, macros (.xlsm), XXE, ZIP bombs: rejected/flagged at import (06 §import lint).
- Formula injection in injected data: neutralised (`=`, `+`, `-`, `@` prefix escaped) (06b).
