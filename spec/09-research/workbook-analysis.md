# Workbook analysis (verified by code)

Purpose: ground truth for the spec. Audience: implementers. Status: verified. Dependencies: none.
Inputs to read: `_state/evidence.md` (E1–E20).

## 1. What the workbook is

Monthly heat-energy report, one building, heat calculator Эльф-03. 73 sheets, 2021-06 → 2026-10, one per billing period. Period runs 23rd → 23rd (with splits). Sheet names MM.YY + suffixes. File `.github/ai/input_report.xlsx` (~1.9 MB).

## 2. Two layouts (verified)

| Layout | Sheets | Raw header (V13:…) | Daily print formulas (row 15) |
|--------|--------|--------------------|-------------------------------|
| A | 12: 06.21…03.22 | Дата, tраб, V1, V2, T1, T2, Td, Q1 | `B15='=V15'`, `E15='=W15'`, `K15='=X15'`, `L15='=Y15'`, `M15='=K15-L15'`, `N15='=Z15'`, `O15='=AA15'`, `T15='=AC15'` |
| B | 61: 04.22…10.26 2 | Дата, Причина ненаработки, Наработка, Q1_под, V1_под, V1_обр, T1_под, T1_обр, Причина_2, Наработка_2, Vc | `B15='=V15'`, `E15='=X15'`, `I15='=Z15'`, `J15='=AA15'`, `K15='=Z15'`, `L15='=AA15'`, `M15='=I15-J15'`, `N15='=AB15'`, `O15='=AC15'`, `P15='=N15-O15'`, `Q15='=AH15'`, `T15='=Y15'` |

Both: D,F,G,H,R,S,U literal 0; counters rows 8–11; totals row 49; signatures rows 52–56; 79 merges; Arial 16; A4 landscape.

## 3. Anatomy (Layout B, sheet 10.25)

- Header: `B1` organisation, `K1` month name, `L1` year, `M1:S1` (empty), `B3` passport composite.
- Device params rows 4–6, B…T; row 6 values all 0 (E19).
- Counters: row 9 opening (date `B9`), row 10 closing (date `B10`), row 11 delta. Used columns F=М1(t), G=М2(t), P=Q(Гкал), S=Тш(h).
- Daily table rows 15–48 (capacity 34). Totals row 49. Signatures rows 52–56; Тн note at `R52`, value at `T55`.
- Raw zone V13:AF, aligned 1:1 with print rows (row 15 = first day).

## 4. Defect scan (D1–D14, counts verified)

| ID | Verified count / evidence |
|----|---------------------------|
| D1 | B9/B10 typos on ≥15 sheets (E17): day/month swaps, off-by-days, month errors |
| D2 | 22 distinct `B10` refs (`=B45`×24 …) (E16) |
| D3 | `Q49='=SUM(Q15:Q41)'` truncated + `T49='=AVERAGE(SUM(T15:T48))'` on all 73 sheets (E7) |
| D4 | 1521/1888 raw dates stored as text (E8) — prompt said 1258/1561; verified higher |
| D5 | 12.25 rows 43–44 exact copies of 41–42 (E13) |
| D6 | AL:AU stray block 80–210 cells/sheet on many sheets; 1336 column dims (E14) |
| D7 | 17 non-MM.YY sheet names (`'1023 '`, `'1124'`, `'с 01. 07'`, …) |
| D8 | Missing 08.22, 04.26, 05.26; resets 09.22, 06.26 with no event record (E10, E11) |
| D9 | Header drift: K1/L1 hand-typed, inconsistent case (`МАЙ` vs `май` vs `март` stale on 04.22), contract empty |
| D10 | `K15=Z15` exactly (E15): М1 holds V1 volume |
| D11 | 503/1879 numeric reasons (E9) — prompt said 176; verified higher |
| D12 | Q(V3)=AH15 where AH empty → always 0; D,F,G,H,R,S,U literal 0 |
| D13 | `B15` format `mm-dd-yy` (E18) |
| D14 | Formulas duplicated across 73 sheets (E4–E7 identical) |

## 5. Cross-sheet facts

- Chain: opening = previous closing except resets 09.22, 06.26 (E10).
- Splits by name (9 groups): 09.21, 04.22, 07.22, 10.22, 05.23, 05.24, 10.24, 10.25, 10.26. Date-based splits are more numerous (e.g. 05.25→06.25 boundary at 20.05).
- 06.22 anomaly: P11=685.06 vs F11=693.42 (E12).
- Plausibility: Q/V1 ≈ 0.003–0.006 in 10.25 (prompt said 0.01–0.03; verified lower). Daily Q ≈ V1·ρ(t1)·(t1−t2)/1000 within a few % is the seed check; exact band derived in 07 (VR-012).

## 6. Discrepancies vs prompt hypothesis

See `evidence.md` footer. Spec uses verified values throughout.

## 7. Machine-readable outputs

- `schema/report-form.layoutA.json`, `schema/report-form.layoutB.json` — cell maps (merges, fonts, formats, formulas).
- `schema/bindings.heat-layoutA.json`, `schema/bindings.heat-layoutB.json` — answer-key bindings (Q1 decision: fill print form directly; platform-computed aggregates fix D3).
