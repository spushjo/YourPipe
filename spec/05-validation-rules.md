# 05 — Validation and reconciliation rules

Severity levels:

* **B**, blocking: it prevents finalisation and, at import level, prevents the file's records from being used.
* **W**, warning: it must be acknowledged before finalisation.
* **I**, info: no action is needed.

"Locked" means the severity cannot be lowered (FR-082). Messages are i18n keys `vr.<id>`. The Russian text is normative and the English text is given for reviewers. Placeholders are in `{}`. Every rule is a pure function registered in `internal/validate/catalog.json`.

Parameters live in settings `validation.*` and can be overridden per group or object.

## 5.1 Import-level rules (scope: upload file)

| ID | Code | Sev. | Locked | Condition (exact) | Message (ru / en) | Tests |
|---|---|---|---|---|---|---|
| VR-001 | ENCODING_UNDETECTED | B | yes | No BOM, strict UTF-8 fails, and cp1251 decoding yields < 95 % Cyrillic/ASCII letters | «Не удалось определить кодировку файла {file}. Сохраните файл в UTF-8 или Windows-1251.» / "Cannot detect the encoding of {file}. Save it as UTF-8 or Windows-1251." | TC-005 |
| VR-002 | HEADER_NOT_FOUND | B | yes | No row within the first 20 non-empty rows maps ≥ 60 % of its non-empty cells to the descriptor's header synonyms | «В файле {file} не найдена строка заголовков архива.» / "No archive header row found in {file}." | TC-029 |
| VR-003 | REQUIRED_CHANNEL_MISSING | B | yes | A channel listed in the descriptor's `required` (default: stamp, uptime_h, heat_gcal, vol_supply_m3, vol_return_m3, temp_supply_c, temp_return_c) is absent | «В файле {file} нет обязательного столбца «{channel}».» / "Required column '{channel}' is missing in {file}." | TC-022, TC-715 |
| VR-004 | DATE_UNPARSEABLE | B | yes | A non-empty stamp cell matches none of the allowed formats | «Строка {row}: не распознана дата «{value}».» / "Row {row}: unrecognised date '{value}'." | TC-011 |
| VR-005 | DATE_FORMAT_AMBIGUOUS | B | no (→W only with a descriptor-pinned format) | ≥ 2 formats parse all stamps into strictly increasing 1-day sequences | «Неоднозначный формат даты в {file}: {formats}. Укажите формат вручную.» / "Ambiguous date format in {file}: {formats}. Choose one." | TC-013, TC-014 |
| VR-006 | NUMBER_UNPARSEABLE | B | yes | A cell of a numeric channel is non-empty and not parseable under the detected decimal separator (after removing spaces/NBSP and normalising `−`/`–` to `-`) | «Строка {row}, столбец «{column}»: «{value}» не является числом.» / "Row {row}, column '{column}': '{value}' is not a number." | TC-023, TC-024 |
| VR-007 | SERIAL_NOT_FOUND | W | no | No serial from the title, metadata or filename | «Серийный номер прибора не найден в {file}. Выберите объект вручную.» / "Device serial not found in {file}. Assign an object manually." | TC-018, TC-719 |
| VR-008 | OBJECT_NOT_MATCHED | W | no | No active device assignment matches model+serial at the first stamp | «Прибор {model} №{serial} не привязан ни к одному объекту. Файл помещён во входящие.» / "Device {model} #{serial} is not assigned to any object; file moved to inbox." | TC-129, TC-404 |
| VR-009 | SERIAL_MISMATCH | B | no | User assigns a file whose serial ≠ the object's current device serial, without a replacement event | «Серийный номер в файле ({file_serial}) не совпадает с прибором объекта ({object_serial}). Оформите замену прибора.» / "File serial {file_serial} differs from the object's device {object_serial}. Record a device replacement." | TC-128 |
| VR-010 | UNKNOWN_COLUMN | W | no | A header cell maps to no channel | «Столбец «{column}» не распознан и не используется в отчёте.» / "Column '{column}' is not recognised and is not used." | TC-021, TC-716 |
| VR-011 | TIMESTAMP_NOT_ALIGNED | W if |offset| ≤ 59 s from 00:00, else B | no | The stamp's time of day ≠ 00:00:00 | «Строка {row}: время {time} отличается от 00:00 — {action}.» (action: «округлено до 00:00» / «запись отклонена») / "Row {row}: time {time} is not 00:00 — {action}." | TC-015, TC-016 |
| VR-012 | EMPTY_ROWS_IGNORED | I | — | Rows where every cell is empty or only delimiters, after the last data row or between data rows | «Пропущено пустых строк: {count}.» / "{count} empty rows ignored." | TC-025, TC-714 |
| VR-013 | ROW_MALFORMED | B | yes | A non-empty row has a field count ≠ the header field count (after trimming trailing empty fields) | «Строка {row}: {found} полей вместо {expected}.» / "Row {row}: {found} fields instead of {expected}." | TC-030 |

## 5.2 Record-level rules (scope: canonical records of a device)

| ID | Code | Sev. | Locked | Condition | Message (ru / en) | Tests |
|---|---|---|---|---|---|---|
| VR-020 | DUPLICATE_IDENTICAL | I | — | ≥ 2 sources give the same stamp with all channel values equal within 1e-9 and equal status sets | «{date}: запись повторяется в {files}; использована одна.» / "{date}: duplicate record in {files}; one kept." | TC-100, TC-718 |
| VR-021 | DUPLICATE_CONFLICT | B | yes | Same stamp, any value or status differs | «{date}: разные значения в {files} ({diffs}). Выберите источник.» / "{date}: conflicting values in {files} ({diffs}). Choose a source." | TC-101 |
| VR-022 | UPTIME_OUT_OF_RANGE | B | yes | `uptime_h` < 0 or > interval_hours (24) + 0.01 | «{date}: наработка {value} ч вне диапазона 0–24 ч.» / "{date}: operating time {value} h outside 0–24 h." | TC-102, TC-103 |
| VR-023 | NEGATIVE_QUANTITY | B | yes | Any of heat_gcal, vol_*, mass_*, aux_volume_m3 < 0 | «{date}: отрицательное значение «{channel}» = {value}.» / "{date}: negative {channel} = {value}." | TC-104 |
| VR-024 | NEGATIVE_DT | W | no | temp_supply_c − temp_return_c < 0 | «{date}: t1 ({t1}) меньше t2 ({t2}).» / "{date}: t1 ({t1}) is below t2 ({t2})." | TC-105 |
| VR-025 | UNKNOWN_STATUS_CODE | W | no | A normalised status token is not in the adapter's status dictionary | «{date}: неизвестный код состояния «{code}». Добавьте его в справочник.» / "{date}: unknown status code '{code}'. Add it to the dictionary." | TC-106, TC-422 |
| VR-026 | NON_OK_STATUS | W | no | ≥ 1 record in the report has a status token whose class ≠ ok. One result per report, listing the days and codes and how they were treated in the totals (per `affects_totals`) | «Нештатные коды в {n} сутках: {list}. В итогах: {treatment}.» / "Non-OK status on {n} days: {list}. Totals treatment: {treatment}." | TC-107 |
| VR-027 | STATUS_UPTIME_INCONSISTENT | W | no | (status = Ok and uptime < 24 − 0.01) or (status ≠ Ok and uptime = 24) | «{date}: код «{status}» не согласуется с наработкой {uptime} ч.» / "{date}: status '{status}' inconsistent with operating time {uptime} h." | TC-108 |
| VR-028 | SUPPLY_RETURN_IMBALANCE | W | no | uptime > 0 and abs(V1 − V2) / max(V1, 0.001) × 100 > `imbalance_pct` (default 2.0) | «{date}: расхождение V1/V2 {pct}% превышает {limit}%.» / "{date}: V1/V2 imbalance {pct}% exceeds {limit}%." | TC-109 |
| VR-029 | OUTLIER | W | no | value > `outlier_k` (default 5) × median of the same channel over the report and median > 0 | «{date}: «{channel}» = {value} более чем в {k} раз выше медианы.» / "{date}: {channel} = {value} exceeds {k}× median." | TC-110 |
| VR-030 | TEMPERATURE_OUT_OF_RANGE | W | no | temp_* outside [`temp_min`, `temp_max`] (0, 150) | «{date}: температура {channel} = {value} °C вне диапазона.» / "{date}: {channel} = {value} °C out of range." | TC-111 |

## 5.3 Period and report rules (scope: report version)

| ID | Code | Sev. | Locked | Condition | Message (ru / en) | Tests |
|---|---|---|---|---|---|---|
| VR-040 | MISSING_DAYS | B (W with `gaps.policy=render_blank`) | no | An expected stamp has no record | «Нет данных за сутки: {dates}.» / "No data for: {dates}." | TC-112, TC-717 |
| VR-041 | PERIOD_INCOMPLETE | W for draft, B at finalisation | yes (at finalisation) | Last available stamp < period end stamp | «Данные заканчиваются {last}, период — по {end}. Отчёт можно сохранить только как черновик или разделить период.» / "Data ends {last}; period ends {end}. Save as draft or split." | TC-113, TC-505 |
| VR-042 | RECORDS_OUTSIDE_PERIOD | I | — | ≥ 1 record of the uploaded files is outside the period | «Вне периода и не учтено: {count} записей ({range}).» / "{count} records outside the period ({range}) ignored." | TC-114 |
| VR-043 | OVERLAP_IDENTICAL | I | — | Stamp covered by a Final report and values equal | «{dates} уже учтены в отчёте {label}; данные совпадают.» / "{dates} already in report {label}; values match." | TC-115, TC-504 |
| VR-044 | OVERLAP_CONFLICT | B | yes | Stamp covered by a Final report and values differ | «{date}: данные отличаются от отчёта {label} ({diffs}). Переформируйте отчёт {label}.» / "{date}: values differ from report {label} ({diffs}). Regenerate {label}." | TC-116, TC-504 |
| VR-045 | CHAIN_DISCONTINUITY | B | yes | For a counter: opening ≠ round_policy(previous closing) by more than 1e-9, and no event at the boundary | ««{counter}»: начальное {opening} ≠ конечному {prev_closing} отчёта {prev_label}. Оформите сброс/замену или корректировку.» / "{counter}: opening {opening} ≠ closing {prev_closing} of {prev_label}. Record a reset/replacement or override." | TC-117, TC-503 |
| VR-046 | COUNTER_NOT_MONOTONIC | B | yes | closing < opening for a cumulative counter | ««{counter}»: конечное значение меньше начального.» / "{counter}: closing below opening." | TC-118, TC-607 |
| VR-047 | OVERRIDE_WITHOUT_REASON | B | yes | opening_override event with a reason shorter than 5 characters | «Укажите причину корректировки начальных значений.» / "Give a reason for the opening override." | TC-119 |
| VR-048 | DEVICE_CHANGED_WITHOUT_EVENT | B | yes | The serial of records in the period ≠ the serial of the previous report and there is no replacement event | «Сменился прибор ({old} → {new}) без оформления замены.» / "Device changed ({old} → {new}) without a replacement event." | TC-120 |
| VR-049 | REPORTING_GAP | W | no | The previous Final report's end stamp < this period's start stamp | «Между отчётами {prev_label} и {label} нет отчётов за {range}.» / "No reports between {prev_label} and {label} for {range}." | TC-121 |
| VR-050 | LABEL_PERIOD_MISMATCH | B | no | The label computed from the period ≠ the label stored for it (for example after a manual rename or a boundary override moving the end into another month) | «Название {label} не соответствует периоду {start}–{end}.» / "Label {label} does not match period {start}–{end}." | TC-122 |
| VR-051 | CAPACITY_EXCEEDED | I | — | n > template capacity | «Добавлено строк в таблицу: {k}.» / "{k} rows inserted into the table." | TC-304 |
| VR-052 | REQUIRED_TEMPLATE_FIELD_EMPTY | W | no | A bound object field (for example contract_number) is empty | «Поле «{field}» объекта не заполнено.» / "Object field '{field}' is empty." | TC-123 |
| VR-053 | PREDECESSOR_STALE | B | yes | The previous report in the chain has a newer Final version whose closing values differ from this report's opening values | «Предыдущий отчёт {prev_label} изменён; переформируйте этот отчёт.» / "Previous report {prev_label} changed; regenerate this report." | TC-124 |

## 5.4 Template-learning rules (scope: profile version)

| ID | Code | Sev. | Locked | Condition | Message (ru / en) | Tests |
|---|---|---|---|---|---|---|
| VR-060 | BINDING_UNCONFIRMED | B | yes | A binding with confidence < `learn.auto_accept` is not confirmed | «Подтвердите привязку «{field}» (уверенность {conf}).» / "Confirm binding '{field}' (confidence {conf})." | TC-220 |
| VR-061 | BROKEN_FORMULA_REFERENCE | W at learning (fix proposed) | no | A display formula references cells that are empty in ≥ 90 % of data rows and are not in a raw zone | «Столбец «{label}» ссылается на пустой столбец {ref}. Предлагается: {fix}.» / "Column '{label}' references empty column {ref}. Proposed: {fix}." | TC-211 |
| VR-062 | INCONSISTENT_TOTAL_RANGES | W (auto-fixed) | no | Totals-row aggregates cover different row ranges | «Итоги считаются по разным диапазонам ({ranges}); будут приведены к строкам данных.» / "Totals use different ranges ({ranges}); they will be normalised to data rows." | TC-212 |
| VR-063 | NESTED_AGGREGATE | W (auto-fixed) | no | An aggregate wraps another aggregate (for example AVERAGE(SUM())) | «В итоге «{label}» вложенная функция {formula}; будет использована {fix}.» / "Total '{label}' nests {formula}; {fix} will be used." | TC-213 |
| VR-064 | FOREIGN_REGION | W | no | Cells that belong to no region and are unreferenced | «Найдены посторонние данные {range}. Политика: {policy}.» / "Foreign data at {range}. Policy: {policy}." | TC-208 |
| VR-065 | STALE_TEMPLATE_VALUES | W | no | A summary date in the sample sheet ≠ the date implied by the sheet's own raw data | «Дата «{label}» в образце ({value}) не соответствует данным ({expected}); в отчётах вычисляется.» / "Sample date '{label}' ({value}) contradicts data ({expected}); it will be computed." | TC-214 |
| VR-066 | TEMPLATE_UNSAFE | B | yes | Macros (`vbaProject.bin`), external links, OLE objects, or the `.xlsm`/`.xls` extension | «Шаблон содержит макросы или внешние ссылки и не может быть использован.» / "Template contains macros or external links and cannot be used." | TC-215, TC-425 |
| VR-067 | REGION_NOT_FOUND | B | yes | A required region (daily header, data rows, totals) is not detected | «В шаблоне не найдена область «{region}». Отметьте её вручную.» / "Region '{region}' not found in the template. Mark it manually." | TC-216, TC-703 |

## 5.5 Generation and reconciliation rules (scope: report version)

| ID | Code | Sev. | Locked | Condition | Message (ru / en) | Tests |
|---|---|---|---|---|---|---|
| VR-070 | RECALC_UNAVAILABLE | W (B when `recalc.required=true` at finalisation) | no | LibreOffice is absent, times out (60 s) or exits non-zero | «Пересчёт LibreOffice недоступен ({reason}); использован встроенный расчёт.» / "LibreOffice recalculation unavailable ({reason}); built-in evaluator used." | TC-318 |
| VR-071 | RECALC_MISMATCH | B | yes | For any bound output cell: abs(recalculated − independent) > `recalc.tolerance_abs` (1e-9) after rounding both to the display decimals + 6 | «Несовпадение в «{label}» ({date}): в файле {file_value}, расчёт {expected}.» / "Mismatch in '{label}' ({date}): file {file_value}, expected {expected}." | TC-319, TC-601 |
| VR-072 | TOTALS_RANGE_INVALID | B | yes | Generator self-check: an aggregate range ≠ [first data row, last data row], or a formula references a cell outside the bound regions | «Внутренняя ошибка формирования итогов ({detail}).» / "Internal totals generation error ({detail})." | TC-315 |
| VR-073 | OUTPUT_STRUCTURE_MISMATCH | B | yes | Structural diff vs template outside allowed changes (merges, styles, widths, heights, page setup) | «Структура листа изменена непредусмотренно: {diff}.» / "Unexpected sheet structure change: {diff}." | TC-313 |
| VR-074 | TEXT_DATE_IN_OUTPUT | B | yes | A cell bound to a date contains text | «Дата в «{label}» записана текстом.» / "Date in '{label}' written as text." | TC-314 |
| VR-075 | FORMULA_ERROR_VALUE | B | yes | Any cell evaluates to `#REF!`, `#DIV/0!`, `#VALUE!`, `#NAME?` or `#N/A` after recalculation | «Ошибка формулы {error} в «{label}».» / "Formula error {error} in '{label}'." | TC-320 |

## 5.6 Meaning of non-Ok statuses for the totals (decision)

* The device already accounts for non-operation in its own values: rows with Наработка = 0 have their own Q, V and T values (observed in `06.26`, where `Q1_под` is still present on zero-uptime days). The system therefore **does not alter or impute values**.
* SUM totals include every record as delivered. AVERAGE totals include every record whose status classes all have `affects_totals = include` (the default for all codes). Admins may set `exclude_from_averages` per code. Neither choice changes the cumulative counters.
* No Тн or НС/ДС value is derived from status codes until the domain owner confirms the rule (AQ-04, AQ-06, AQ-07). VR-026 makes the affected days visible on every report.

## 5.7 Reconciliation procedure

1. The independent calculator `internal/reconcile/calc.go` computes, for every bound output, directly from canonical records with decimal arithmetic. It shares no code with the formula renderer or its evaluator. It computes: each daily display value, each total, each summary value and each date.
2. The generated workbook is recalculated by LibreOffice (`soffice --headless --calc --convert-to xlsx:"Calc MS Excel 2007 XML" --outdir tmp`). The recalculated file is read with excelize (cached values).
3. For each output role, the recalculated value is compared with the independent value (VR-071), every cell is scanned for error values (VR-075), and bound date cells are checked for text (VR-074).
4. If every check passes, the recalculated file (with cached values) becomes the stored output. Otherwise the version stays Draft and the results are stored with the offending cell roles.
