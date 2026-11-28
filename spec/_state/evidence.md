# Evidence log (grounded facts only)

Workbook: `.github/ai/input_report.xlsx` (73 sheets, ~1.9 MB), verified by openpyxl 3.1.5 (formulas pass + cached-values pass), 2026-11-28.

| # | Fact | Source (cell/file + value/quote) |
|---|------|----------------------------------|
| E1 | 73 sheets, names MM.YY + suffixes | `wb.sheetnames` list; e.g. `'10.25 2'`, `'1023 '`, `'1124'` |
| E2 | Layout A: 12 sheets 06.21–03.22, raw hdr `Дата|tраб|V1|V2|T1|T2|Td|Q1` | `06.21!V13:AC13` = `['Дата','tраб','V1','V2','T1','T2','Td','Q1']` |
| E3 | Layout B: 61 sheets 04.22–10.26 2, raw hdr `Дата|Причина|Наработка|Q1_под|V1_под|V1_обр|T1_под|T1_обр|…|Vc` | `10.25!V13:AF13` |
| E4 | Daily formulas Layout B row 15 | `10.25!B15='=V15'`, `E15='=X15'`, `I15='=Z15'`, `K15='=Z15'`, `M15='=I15-J15'`, `N15='=AB15'`, `P15='=N15-O15'`, `Q15='=AH15'`, `T15='=Y15'`; D,F,G,H,R,S,U literal 0 |
| E5 | Daily formulas Layout A row 15 differ | `06.21!E15='=W15'`, `K15='=X15'`, `L15='=Y15'`, `M15='=K15-L15'`, `T15='=AC15'` |
| E6 | Counter chain | `10.25!F10='=F9+K49'`, `G10='=G9+L49'`, `P10='=P9+T49'`, `S10='=S9+E49'`; `B10='=B20'` (hand-linked) |
| E7 | Totals row 49 identical all sheets | `10.25!E49='=SUM(E15:E48)'`, `Q49='=SUM(Q15:Q41)'` (truncated), `T49='=AVERAGE(SUM(T15:T48))'` |
| E8 | Text dates in raw zone | 1521 of 1888 non-empty V15:V48 cells are `str` (openpyxl `isinstance(v,str)`) |
| E9 | Numeric reason codes | 503 of 1879 non-empty W cells are numeric; value `24` occurs 495×; `'Ok'` 1248× |
| E10 | Resets at 09.22 and 06.26 | `09.22!F9=4607.4` (prev `07.22 (2)!F10=67745.33`); `06.26!F9=525.491` (prev `03.26!F10=200254.5`) |
| E11 | Missing sheets 08.22, 04.26, 05.26 | Absent from `wb.sheetnames` |
| E12 | 06.22 anomaly | `06.22!P11=685.06`, `F11=693.42` → ≈0.99 Гкал/t vs ≈0.004 in 10.25 |
| E13 | 12.25 lag-copy | `12.25!Y43=5.9,Z43=179.3` equals `Y41,Z41`; `Y44=5.71,Z44=162.4` equals `Y42,Z42` |
| E14 | Stray block AL:AU | `10.25!AL18=datetime(2022,7,1)`, 80 cells in AL:AU; `07.22 (2)` 210 cells; 1336 column-dimension entries |
| E15 | M1=V1 conflation | `10.25!K15=361.5` equals `Z15=361.5` equals `I15=361.5` |
| E16 | B10 hand-links: 22 distinct refs | `=B45`×24, `=B44`×11, … (Counter over all 73 sheets) |
| E17 | B9/B10 typos | `10.23 2!B9=2023-09-02` vs prev `1023 !B10='02.10.2023'` (day/month swap); `05.23 2!B9=2023-04-25` vs prev `26.04.2023`; `04.22 с 18!B9=2022-03-18` vs prev `18.04.2022` |
| E18 | Fonts/formats | `10.25!B1` Arial 16, `B15` number_format `mm-dd-yy`, `E15` `0.00`; 79 merges; A4 landscape (paperSize 9) |
| E19 | Device params row 6 all 0 | `10.25!B6:T6` all `0` (except D6 empty) |
| E20 | Drawings are text boxes (OMML) | `xl/drawings/drawing1.xml` contains `m:t>𝑄</m:t>` (Cambria Math); 73 drawing parts; openpyxl drops all 73 on round-trip |

3x-ui (github.com/MHSanaei/3x-ui, GPL-3.0, 50842 stars, main branch, fetched 2026-11-28 via api.github.com):

| # | Fact | Source |
|---|------|--------|
| E21 | Go 1.27, module `github.com/mhsanaei/3x-ui/v3`, Gin + GORM | `go.mod` |
| E22 | SQLite default (mattn/go-sqlite3, CGO) + PostgreSQL optional | `go.mod`, `CLAUDE.md`, `.env.example` (`XUI_DB_TYPE`, `XUI_DB_DSN`) |
| E23 | Frontend React 19 + Ant Design 6 + Vite 8 + TS, built to `internal/web/dist/`, embedded via `embed.FS` | `frontend/package.json`, `Dockerfile`, `CLAUDE.md` |
| E24 | Single binary, Docker + docker-compose, install.sh + systemd, env-var config `XUI_*` | `Dockerfile`, `docker-compose.yml`, `install.sh`, `.env.example` |
| E25 | OpenAPI generated via `tools/openapigen`; `frontend/public/openapi.json` (598 KB) | `tools/openapigen/`, `Makefile` (`gen` target) |
| E26 | i18n key-based JSON (`internal/web/translation/*.json`), i18next + go-i18n | `internal/web/translation/`, `go.mod` |
| E27 | PWA manifest present | `frontend/public/manifest.webmanifest` |
| E28 | "intended for personal use only" | `README.md` quote |
| E29 | API tokens + sessions; CLI `-getApiToken` | `main.go` (`cli-fallback`, `install` token names) |

xlsx spike (openpyxl 3.1.5 + Pillow, 2026-11-28):

| # | Fact | Source |
|---|------|--------|
| E30 | Stress round-trip preserves merges, formats, formulas, CF, DV, defined names, freeze, hidden rows/cols, comments, images | `/tmp/xlsx_spike.py` output |
| E31 | Reference round-trip: 302 → 81 ZIP parts; all 73 `xl/drawings/*`, 73 `printerSettings/*.bin`, `calcChain.xml`, `sharedStrings.xml` dropped | ZIP namelist diff |
| E32 | Cell-level fidelity preserved (merges 79, formulas, formats) despite part loss | Post-RT readback |

Discrepancies vs prompt hypothesis (recorded, spec uses verified values):
- Text dates 1521/1888 (prompt: 1258/1561) — higher.
- Numeric reason 503/1879 (prompt: 176) — much higher; dominant value 24.
- Q/V1 in 10.25 ≈0.003–0.006 (prompt: 0.01–0.03) — lower; 06.22 ≈0.99 confirmed.
- Stray AL:AU block present on many sheets (80–210 cells), not only 10.25/12.25.
- Split sheets by name: 9 MM.YY groups (prompt listed 11 split dates; date-based splits are more numerous — see workbook-analysis).
