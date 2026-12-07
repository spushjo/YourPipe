# 01 — Findings (Phase 0: evidence from the two example files)

> Status: final for spec v1.0 · Date: 2026-12-07
> Every statement in this document was produced by the scripts in `spec/_evidence/` (openpyxl 3.1.5, LibreOffice headless). Rerun them with the commands in §1.10. Cell addresses refer **only** to the example files. They are evidence, not design inputs. The design never relies on them (see 03 §4 and the check in 07 §8).
>
> **Fixture data notice.** The examples contain real organisational data: a management company name, a street address, a phone number and a device serial. In this spec these values appear only where needed as evidence. The phone number is redacted. Generic code, logs and non-fixture tests must not contain them (NFR-006).

## 1.1 Files analysed

| Fixture ID | File | Facts |
|---|---|---|
| FX-CSV-ELF-1 | `one_input_example1.csv` | 2 303 bytes; UTF-8 **with BOM** (`EF BB BF`); 36 lines, all terminated by **CRLF** (36 CRLF, 0 bare LF); delimiter `,`; decimal `.`; no quoting needed |
| FX-XLSX-JRN-1 | `finished_journal_reports_example.xlsx` | 362 938 bytes; 13 visible worksheets; no defined names, data validations, conditional formats or images; no macros |
| FX-XLSX-LEGACY (supplementary) | `.github/ai/input_report.xlsx` (already in this repo) | 73 sheets from `06.21` to `10.26 2`. It was used **only** to test generality claims (§1.8). It is not one of the two attached files. |

## 1.2 The CSV export (FX-CSV-ELF-1)

* Line 1 (title): `Архив прибора:Эльф (19503113).Посуточный архив` followed by 10 empty fields. It holds the device model `Эльф`, the serial `19503113` in parentheses, and the archive type `Посуточный архив` (daily archive).
* Line 2 (header, 11 columns): `Дата, Причина ненаработки, Наработка, Q1_под, V1_под, V1_обр, T1_под, T1_обр, Причина ненаработки_2, Наработка_2, Vc`.
* Lines 3–36: 34 data rows, stamped `10/20/2026 0:00` … `11/22/2026 0:00` (format `M/D/YYYY H:mm`). The days are contiguous, with no duplicates.
* Status column 1: 33 × `Ok` and 1 × `Vпод_min;Vобр_min;` (stamp 10/26/2026, Наработка 23.88). Status column 2 (`_2`): 34 × `Ok`. `Vc` is 0 or 0.1.
* **Homoglyphs:** `V` and `T` in the status codes and channel headers are **Latin**, while `под`/`обр` are Cyrillic. The code `Tпод_Тобр;` in the workbook starts with a Latin `T` and contains a **Cyrillic** `Т` (verified per code point). Comparing these labels with plain string equality is therefore unreliable.
* The CSV header is **identical** to the raw-data header in the workbook (row 13, columns V:AF), as checked by `compare_csv_overlap.py`.

## 1.3 Workbook structure (FX-XLSX-JRN-1)

* Sheets: `10.25`, `10.25 2`, `11.25`, `12.25`, `01.26`, `02.26`, `03.26`, `06.26`, `07.26`, `08.26`, `09.26`, `10.26`, `10.26 2`. There are no `04.26` or `05.26` sheets.
* Every sheet has used range `B1:AU62` and the **same 79 merged ranges** (for example `B1:J1`, `B3:U3`, `B13:C13`, `B15:C15` … `B49:C49`, `M1:S1`, `R52:U54`). All static labels are identical except `K1` (month name) and `L1` (year).
* Page setup: landscape, paper size 9 (A4), scale 37, no print area, no print titles, no freeze panes. Fonts: Arial 16 in the report area, Aptos Narrow 11 in the raw zone.
* The sheet XML declares widths for thousands of columns, far beyond the used range (`IW` … `WWF`). These are leftover artefacts.
* Number format of the date cells `B9`, `B10`, `B15` and `V15` is `mm-dd-yy`, a US-style display in a Russian report.

### 1.3.1 Regions (sheet `10.25`; identical layout on all sheets)

| Region | Rows | Evidence |
|---|---|---|
| Title block | 1–3 | `B1` = `Управляющая организация ООО Интарный 24`; `K1` = month (`октябрь`); `L1` = `2025 г.`; `M1` = `Договор  № ` (**contract number empty**); `B3` = address line `Адрес: г. Владивосток, ул. Барбюса 18 Телефон: [redacted]  Ответственное лицо: Тепловычислитель: Эльф - 03   №19503113  Индификатор: ______` |
| Device settings table | 4–6 | Labels in rows 4–5 (`Отсечка Gо1`, `Вес ипульса, м3/имп`, `ЧР`, `AQ` …). Row 6 holds `0` in B,C,E…T; **`D6` is blank**. |
| Period summary | 8–11 | Row 8 labels: `Дата`, `V1, м3`, `V2, м3`, `М1, т`, `М2, т`, `V3, м3`, `М3, т`, `Qот, Гкал`, `Qг, Гкал`, `Q, Гкал`, `Ти,ч`, `Тш,ч`, `Тн,ч`. Row 9 is the start (`B9` date and constants `F9`, `G9`, `P9`, `S9`). Row 10 is the end (`B10` = `=B<last data row>`, `F10` = `=F9+K49`, `G10` = `=G9+L49`, `P10` = `=P9+T49`, `S10` = `=S9+E49`). Row 11 is `За период` (`F11` = `=F10-F9` etc.). H, I, J and M in rows 9–11 are constant `0`. |
| Daily table header | 13 | `Сутки`, `Ти,ч`, `Тш,ч`, `Тн,ч`, `НС`, `ДС`, `V1, м3`, `V2, м3`, `М1, т`, `М2, т`, `Погрешность\nрасходомеров`, `t1,°С`, `t2,°С`, `dt,°С`, `V3, м3`, `М3, т`, `t3,°С`, `Qот, Гкал`, `Qг, Гкал` (B…U) |
| Daily formula rows | 15–46 (32 rows); 47–48 empty | Column pattern on every sheet: B=`=V{r}` (data rows only), D=0, E=`=X{r}`, F/G/H=0, I=`=Z{r}`, J=`=AA{r}`, K=`=Z{r}`, L=`=AA{r}`, M=`=I{r}-J{r}`, N=`=AB{r}`, O=`=AC{r}`, P=`=N{r}-O{r}`, Q=`=AH{r}`, R/S=0, T=`=Y{r}`, U=0 |
| Raw-data zone | 13 (header) + 15… | Columns V:AF carry the 11 CSV headers. Data is pasted from row 15. `V14` holds a stray `,`. |
| Totals | 49 | `B49` = `ИТОГО:`; `E49` = `=SUM(E15:E48)`; `K49`, `L49` SUM; `M49`, `N49`, `O49`, `P49` = `AVERAGE(…15:…48)`; **`Q49` = `=SUM(Q15:Q41)`**; **`T49` = `=AVERAGE(SUM(T15:T48))`**; D, F–J, R, S, U = 0 |
| Signature block | 52–62 | `C52` `Представитель Потребителя`, `F53` `(Должность, Фамилия И.О.)`, `K53` `(Дата)`, `C55` `Отчет принят к расмотрению`, `G56` `(Инспектор, Фамилия И.О.)`, `R52` `Тепловая энергия израсходованная за период нештатных ситуаций (Тн) … (п.61 Методики №99/пр)`, `T55` = 0 |
| Foreign data | AL18:AU18, AL32:AU38 | 80 cells of 2022 data (`AL18` = 2022-07-01, 24, 72.97, …), identical on all 13 sheets and referenced by no formula |

### 1.3.2 Per-sheet facts

`V` = raw-zone date column, `n` = data rows. "Text" means a string `dd.MM.yyyy H:mm:ss`; "dt" means a real datetime.

| Sheet | `K1`/`L1` | Start `B9` | First / last raw stamp | n | Date types | Non-Ok statuses (count) | Наработка ≠ 24 |
|---|---|---|---|---|---|---|---|
| 10.25 | октябрь / 2025 | 23.09.2025 | 24.09.2025 / 29.09.2025 | 6 | 6 text | `Tпод_Тобр;` (1) | 1 row (23.98) |
| 10.25 2 | октябрь / 2025 | 29.09.2025 | 30.09.2025 / 23.10.2025 00:00:01 | 24 | 22 text + 2 dt | — | — |
| 11.25 | ноябрь / 2025 | 23.10.2025 | 24.10.2025 / 23.11.2025 00:00:02 | 31 | 27 text + 4 dt | — | — |
| 12.25 | декабрь / 2025 | **23.10.2025** (stale) | 24.11.2025 / 23.12.2025 | 30 | 28 + 2 | — | — |
| 01.26 | январь / 2026 | 23.12.2025 | 24.12.2025 / 23.01.2026 00:00:02 | 31 | 28 + 3 | `Vпод_min;Vобр_min;` (2) | 2 rows |
| 02.26 | февраль / 2026 | 23.01.2026 | 24.01.2026 / **23.03.2026** | 31 | 30 + 1 | — | — |
| 03.26 | март / 2026 | 23.02.2026 | 24.02.2026 / 23.03.2026 | 28 | 27 + 1 | — | — |
| 06.26 | июнь / 2026 | 25.05.2026 | 26.05.2026 / 22.06.2026 | 28 | 28 text | `Vпод_min;Vобр_min;` (7), `Vпод_min;Vобр_min;Tпод_Тобр;` (1) | 8 rows (7 × 0, 1 × 7.52) |
| 07.26 | июль / 2026 | 22.06.2026 | 23.06.2026 / 22.07.2026 00:00:01 | 30 | 29 + 1 | `Tпод_Тобр;` (6), combined (2) | 8 rows |
| 08.26 | август / 2026 | **22.06.2026** (stale) | 23.07.2026 / 23.08.2026 00:00:01 | 32 | 31 + 1 | `Tпод_Тобр;` (8), combined (1) | 9 rows |
| 09.26 | сентябрь / 2026 | 23.08.2026 | 24.08.2026 / 23.09.2026 00:00:01 | 31 | 29 + 2 | — | — |
| 10.26 | октябрь / 2026 | 23.09.2026 | 24.09.2026 / 05.10.2026 | 12 | 12 text | `Vпод_min;Vобр_min;` (1), `Tпод_Тобр;` (5) | 6 rows |
| 10.26 2 | октябрь / 2026 | 05.10.2026 | 06.10.2026 / 23.10.2026 00:00:01 | 18 | 16 + 2 | — | — |

Status column 2 (`AD`) is `Ok` on every row of every sheet.

### 1.3.3 Time semantics derived from the data

* On regular months the period start equals the 23rd (`11.25!B9` = 23.10.2025). The first raw stamp is the 24th at 0:00, and the last raw stamp is the 23rd of the next month (`11.25`: 24.10 … 23.11, 31 rows).
* Therefore a record stamped *D 0:00* covers the 24 h that **end** at D 0:00, i.e. the consumption day D−1. Under this reading the billing period "23rd–22nd" covers consumption days 23.10 … 22.11. This explains why the start date is shown as 23.10 while the first row is stamped 24.10. The reading is recorded as AQ-01 (09).
* The sheet name and the month in `K1` name the month in which the period **ends**. For example, `10.25` covers stamps from 24.09.2025, and `11.25` covers stamps 24.10–23.11.
* Period boundaries are **not fixed**. `06.26` starts at 25.05. `07.26` runs 22.06 → 22.07 (30 rows). `08.26` runs 23.07 → 23.08 (32 rows, so it is longer than a month). The boundary moved from the 22nd back to the 23rd.
* Splits: `10.25` ends at stamp 29.09 and `10.25 2` starts at `B9` = 29.09. `10.26` ends at 05.10 and `10.26 2` starts at 05.10. In both splits the start date of part 2 equals the end date of part 1.

## 1.4 Cross-sheet continuity (cumulative counters)

Rule tested: start(n+1) = start(n) + Σdaily(n), where М1 uses `V1_под`, М2 uses `V1_обр`, Q uses `Q1_под` and Тш uses `Наработка`. The sums were computed from the raw zone, not from cached values.

| Transition | М1 (`F9`) | М2 (`G9`) | Q (`P9`) | Тш (`S9`) |
|---|---|---|---|---|
| 10.25 → 10.25 2 | exact | exact | exact | +0.02 (27 346.98 carried as 27 347) |
| 10.25 2 → 11.25 … 12.25 → 01.26 | exact | exact | exact | exact |
| 01.26 → 02.26 | exact | exact | exact | +0.48 (30 130.52 → 30 131) |
| 02.26 → 03.26 | exact | exact | exact | exact |
| 03.26 → 06.26 | **−199 729.009** | **−197 805.485** | **−3 873.679** | **−31 379** |
| 06.26 → 07.26 | +0.009 (5 671.991 → 5 672) | +0.005 (5 678.115 → 5 678.12) | −0.001 (40.851 → 40.85) | +0.48 (655.52 → 656) |
| 07.26 → 08.26 | exact | exact | exact | +0.1 (1 373.9 → 1 374) |
| 08.26 → 09.26 | exact | exact | exact | −0.47 (2 141.47 → 2 141) |
| 09.26 → 10.26 | exact | exact | exact | exact |
| 10.26 → 10.26 2 | exact | exact | exact | −0.46 (3 170.46 → 3 170) |

Conclusions:

1. Continuity holds exactly for М1, М2 and Q, except at 03.26 → 06.26 (counter reset or device replacement, INC-08) and at 06.26 → 07.26 (values rounded to 0/2/2 decimals).
2. Тш is carried **rounded to whole hours** (round half up).
3. Cached values carry binary float noise, for example `F9` = 171789.80000000008 on `10.25`.

## 1.5 Totals skew caused by unused formula rows

`AVERAGE(…15:…48)` covers 32 formula rows. Rows that have no raw data evaluate to 0 and are counted, so every sheet with fewer than 32 data rows reports averages that are too low. Cached values compared with the correct average over data rows:

| Sheet | n | t1 avg, cached | t1 avg, data rows | dt avg, cached | dt avg, data rows |
|---|---|---|---|---|---|
| 10.25 | 6 | 13.53 | 72.17 | 0.75 | 4.02 |
| 10.25 2 | 24 | 57.02 | 76.03 | 11.15 | 14.86 |
| 11.25 | 31 | 77.20 | 79.69 | 27.06 | 27.93 |
| 12.25 | 30 | 80.59 | 85.96 | 30.20 | 32.22 |
| 01.26 | 31 | 94.46 | 97.51 | 40.54 | 41.85 |
| 02.26 | 31 | 90.95 | 93.88 | 37.94 | 39.17 |
| 03.26 | 28 | 78.50 | 89.71 | 32.41 | 37.03 |
| 06.26 | 28 | 51.96 | 59.39 | 3.25 | 3.72 |
| 07.26 | 30 | 68.46 | 73.03 | 3.38 | 3.61 |
| 08.26 | 32 | 76.41 | 76.41 | 6.92 | 6.92 |
| 09.26 | 31 | 68.61 | 70.82 | 6.96 | 7.18 |
| 10.26 | 12 | 28.24 | 75.30 | 1.39 | 3.72 |
| 10.26 2 | 18 | 42.70 | 75.91 | 5.04 | 8.96 |

Only `08.26`, which fills all 32 rows, is correct. SUM totals are not affected because the extra terms are 0.

## 1.6 CSV versus the last report (`10.26 2`)

* The CSV stamps 20.10–23.10.2026 overlap the last four rows of `10.26 2` (rows 29–32).
* Rows 29 and 30 (20.10, 21.10) equal the CSV exactly.
* Rows 31 and 32 (22.10, 23.10 at 00:00:01) are copies of rows 29 and 30. The CSV has different values for those stamps: 22.10 is `2.78, 271.9, 272.4, 74.88, 64.43, Vc 0`, not `2.88, 296, 294.6, 75.45, 65.54, Vc 0.1`.
* Impact on the closing values of `10.26 2` (and on the opening of the next report): М1 is overstated by 48.8, М2 by 46.1 and Q by 0.10 Gcal; Тш is unchanged. Closing values corrected from the CSV: М1 = 35 535.1, М2 = 35 514.72, Q = 194.31, Тш = 3 602. The sheet's closing values are 35 583.9, 35 560.82, 194.41 and 3 602.
* The next billing period ("11.26": consumption days 23.10–22.11, stamps 24.10–23.11) is **incomplete** in the CSV, because the last stamp is 22.11 and one record (23.11) is missing. Over the 30 available stamps 24.10–22.11: ΣQ1_под = 89.52, ΣV1_под = 6 039.4, ΣV1_обр = 5 981.7, ΣНаработка = 719.88, avg T1_под = 77.4943, avg T1_обр = 58.0153.

## 1.7 LibreOffice recalculation

`soffice --headless --convert-to xlsx` recalculated `10.25` to `K49` = 2 251.5, `N49` = 13.53156, `T49` = 8.92, `F10` = 174 041.3 and `S10` = 27 346.98. These are identical to the cached Excel values, so LibreOffice is a usable independent recalculation engine (ADR-07).

## 1.8 Supplementary: the legacy workbook already in the repo

Sheet names vary: `до 01.07`, `с 01. 07`, `07.22 (1)`, `1023 ` (trailing space), `1124`, `04.22 с 18`. The 2021 sheets (for example `06.21`) carry a **different raw-data column set**: `Дата, tраб, V1, V2, T1, T2, Td, Q1`. Their display formulas are shifted accordingly (E=`=W15`, K=`=X15`, M=`=K15-L15`, T=`=AC15`; I and J are 0). The summary, totals and regions are at the same positions as in the example. This is direct evidence that a mapping hard-coded to one export layout fails on the same customer's own history (ADR-04, robustness suite 07 §6).

## 1.9 Inconsistency register (each one has a binding resolution)

| ID | Inconsistency (evidence) | Resolution (requirement / rule) |
|---|---|---|
| INC-01 | Column Q (`V3, м3`) formulas reference the empty column AH on every row (`Q15` = `=AH15`). | Learning raises VR-061. The binding is set to the constant 0 / "not measured" (FR-043, FR-057). A generated workbook never references an empty column (VR-072). |
| INC-02 | `Q49` = `SUM(Q15:Q41)` while the other totals use rows 15:48. | Totals are regenerated over the exact data range, the same for all columns (FR-054). Learning reports VR-062. |
| INC-03 | `T49` = `AVERAGE(SUM(T15:T48))`, which equals SUM. | Learning normalises nested aggregates to the single intended function (SUM for energy) and reports VR-063 (FR-054). |
| INC-04 | Unused rows hold formulas that return 0, which skews AVERAGE (§1.5). | Unused rows are cleared of formulas and values, keeping their styles (FR-053). Totals cover only data rows (FR-054). Property TC-601. |
| INC-05 | Stale start date `08.26!B9` = 22.06.2026 (data starts at stamp 23.07). | Summary dates are always computed from the period (FR-055). Learning reports VR-065. |
| INC-06 | Mixed date types: text `dd.MM.yyyy H:mm:ss` and real datetimes with 00:00:01/00:00:02. `10.25!B10` is cached as text. | Parser normalisation (FR-014, VR-011). The output writes real dates only (FR-059, VR-074). |
| INC-07 | `10.26 2` rows 31–32 duplicate the values of 20.10/21.10; the CSV differs (§1.6). | Overlap conflict VR-044 blocks. The user regenerates `10.26 2` as version 2 from the CSV values, and successors are marked stale (FR-024, FR-070, FR-076). |
| INC-08 | Counters drop at `06.26` (`F9` = 525.491 vs 200 254.5 expected). | Chain discontinuity VR-045 blocks unless a reset/replacement event with new opening values exists (FR-032). |
| INC-09 | `06.26` stamps 26.05–01.06 have Наработка 0 and `Vпод_min;Vобр_min;`. | Records are kept and summed as delivered (zeros). VR-026 lists the days. The average policy is configurable (AQ-05). |
| INC-10 | The CSV range 20.10–22.11.2026 overlaps `10.26 2`. | Overlap strategy FR-024: identical stamps are already reported (VR-043, info); differing stamps raise VR-044. |
| INC-11 | `02.26` last raw stamp is 23.03.2026 (expected 23.02), so `B10` shows 23.03.2026. | A stamp outside the period is excluded (VR-042) and the missing 23.02 is reported (VR-040). The end date is computed (FR-055). |
| INC-12 | Тш carried rounded to integer hours. 06.26 → 07.26 carried rounded М1/М2/Q (§1.4). | Carry-over rounding policy per counter (FR-033). The default is exact. The Elf fixture profile sets Тш = 0 decimals, half-up. |
| INC-13 | Stale start date `12.25!B9` = 23.10.2025 (expected 23.11.2025). | As INC-05: dates computed (FR-055), VR-065 at learning. |
| INC-14 | Date cells formatted `mm-dd-yy`. | Output date format comes from the profile; the default is `dd.mm.yyyy` (FR-059). |
| INC-15 | Contract number is empty (`M1` = `Договор  № `). | Object field `contract_number`. When it is empty, VR-052 warns (FR-001, FR-056). |
| INC-16 | Unreferenced 2022 data in AL:AU on every sheet. | Detected as a foreign region (VR-064). The default policy clears it in generated reports (FR-060). |
| INC-17 | Status codes and headers mix Latin and Cyrillic look-alikes. | Label/status normalisation with a homoglyph fold (FR-016, FR-083). |
| INC-18 | Irregular period boundaries (06.26 from 25.05, 07.26 from 22.06, 08.26 with 32 stamps). | The period rule gives the default. A per-report boundary override needs a reason and is audited (FR-003, FR-027). |
| INC-19 | Thousands of column-width entries far beyond the used range. | Preserved byte-for-byte. The generator only touches bound cells (FR-050, NFR-004). |
| INC-20 | Stray `,` in the raw-zone row above the data (`V14`). | Classified as a foreign cell and left unchanged (FR-041). |
| INC-21 | One settings cell blank while its neighbours are 0 (`D6`). | The settings table is static template content and is copied unchanged (FR-041). |
| INC-22 | Binary float noise in cached counters (171789.80000000008). | Decimal arithmetic in the core (NFR-003). |
| INC-23 | Sheet `10.25` (named after October) contains only 23.09–29.09. | Label = month of the period end (FR-028). A split part keeps the label of its billing month and gets a suffix. |

## 1.10 How to reproduce

```bash
python3 -I spec/_evidence/analyze_sheets.py path/to/finished_journal_reports_example.xlsx
```

```bash
python3 -I spec/_evidence/analyze_template.py path/to/finished_journal_reports_example.xlsx
```

```bash
python3 -I spec/_evidence/compare_csv_overlap.py path/to/finished_journal_reports_example.xlsx path/to/one_input_example1.csv
```

```bash
python3 -I spec/_evidence/probe_legacy_layout.py .github/ai/input_report.xlsx
```
