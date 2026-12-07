# Evidence scripts

These scripts are throwaway analysis tools, not product code. They need Python 3 and openpyxl. Pass the file paths as arguments.

| Script | Produces |
|---|---|
| `analyze_sheets.py <xlsx>` | Per-sheet facts, date types, statuses, sums, continuity checks, formula patterns, totals, foreign region (01 §1.3–1.5) |
| `analyze_template.py <xlsx>` | Full label texts, foreign block contents, cross-sheet template identity, formats, page setup (01 §1.3) |
| `compare_csv_overlap.py <xlsx> <csv>` | CSV encoding facts and the overlap with the last sheet (01 §1.2, §1.6) |
| `probe_legacy_layout.py <xlsx>` | Sheet names and raw-zone headers of the legacy workbook (01 §1.8) |
| `check_spec.py [--matrix]` | Spec consistency checks and the traceability matrix (07 §7.8) |

The example files contain real organisational data. Do not commit script output that contains it outside `testdata/fixtures/real/`.
