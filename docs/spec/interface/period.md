# A period

Summary: the page of one period: the table of days, the marks of a day, one day, naming a cause, closing and correcting.
Read this when: you design or build the page of a period or anything opened from it.

What surrounds every page is in [The frame](frame.md).

## The page of a period

`/o/<id>/periods/<id>`. Journeys 1, 2 and 5; C-07 to C-16.

1. **Head:** address, "Ноябрь 2026, 24.10–23.11", meter with model and number, state, and arrows to the period before and after, inactive where there is none.
2. **"Что мешает закрыть"**: every blocker with its days and a button that leads to its solution: name the cause, choose between two values, answer the check, enter the supplier's heat, go to the period before. "Выбрать" and "Проверить" open the first [day](#the-day) they are about, the others a dialog or the page before. Then what is only missing (contract data), as one line that can be opened. If nothing is left: "Всё готово. Можно закрыть." The main button "Закрыть период" is inactive until then.
3. **The days,** the table below.
4. **Totals:** opening and closing readings, the period, means "по 30 дням с показаниями", correction, supplier's heat, heat of the period and, under it, how much of it is estimated. The same order as on the form.
5. **The journal,** once closed: state, "Скачать PDF", "Скачать Excel", "Отметить отправку", "Принят", "Возвращён", earlier journals and what changed between them. "Сделать журнал" if there is none, "Сделать журнал заново" if the newest is ready, failed or returned; the text beside it says whether the new one takes the place of the old or stands beside it.
6. **"Ещё":** move the end, split, undo either, history of this period ([labels](other-pages.md#where-smaller-actions-are)).

## The table of days

Up to 34 rows. Of the 18 value columns of the form it shows the 11 that can have a value, in the form's order, under the form's heading with the full name below in small type; what nobody measures is left to the paper.

| Дата | Отметка | Тш | Тн | V1 | V2 | М1 | М2 | V1−V2 | t1 | t2 | dt | Q |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| day and weekday | [mark](#marks-of-a-day) | h | h | m³ | m³ | t | t | m³ | °C | °C | °C | Gcal |

- Head, date and mark stay in view, the last row holds the totals. All 13 columns fit into 1 000 px, so nothing scrolls sideways from 1 280 px on.
- Numbers are right-aligned with equal digits and always 2 decimals. An empty value is an empty cell, never 0 or a dash.
- A small line chart of heat and volume stands above the table and can be folded away. It shows a change of mode or a gap at a glance, and says nothing that the table doesn't.
- A click on a row, or Enter, opens **the day** at the right side.

## Marks of a day

Each mark is a word and a shape beside the date; colour only adds to it. A day can have several. The line is red because DTF's only orange has a contrast of about 1.9 to 1 on white, too little for a line that means something.

| Mark | Text | Row |
| --- | --- | --- |
| estimate | "расчёт" | italics, light grey |
| typed | "вручную" | pen |
| no value | "нет данных" | hatched, empty cells |
| lost hours without a cause | "нужна причина" | red line at the left |
| cause named | "отключено", "отказ" | |
| a check asks | "проверить" | red line at the left |
| two values | "выбрать" | red line at the left |
| changed after closing | "изменено" | old value struck through under the new |
| a note | "есть замечание" | small sign |

## The day

A panel of 400 px at the side. It stays in view below the top bar while the page is scrolled, is at most as high as the window, and scrolls inside. The table stays usable, and the row one clicked [stays under the pointer](motion-of-actions.md#opening-a-day). While it is open, the table keeps date, mark, Тш, Тн, V1, dt and Q, and the panel shows all 11 values. Below 925 px there is no room beside the table: the day is a dialog there, on a phone one from the lower edge.

- The values with their origin in one sentence: "Из файла «archive.csv», строка 26. Загружен 23.11.2026 в 14:05, И. Петрова", "Введено вручную …, причина …", or "Показаний нет. Повторены показания за 22.11.2026". The file name is a link to the import.
- All earlier values, newest first, each with origin.
- Lost hours: the status codes as the meter wrote them and in Russian, the temperatures, and the choice of the cause.
- Checks: what is wrong, in numbers ("Тепло 11,77 Гкал, по объёму и температурам выходит 2,80"), "Значение верное" with a note, "Исправить".
- Two values: both side by side with the difference, also in a closed period, whose page then says so at its top; "Оставить введённое", "Взять из файла".
- "Исправить вручную": six fields filled with what counts, and the reason.

Arrow up and down in the table go to the next day while the panel is open; in the panel two buttons do.

## Naming a cause

From the blocker or the day. A list of all days that need one, with hours lost, status codes and temperatures. Days are ticked, all at first; then "Тепло было отключено" or "Прибор не работал", with what follows from it under each: "Корректировки не будет", "Добавится 8,82 Гкал по формуле п. 61". The sum is asked from the server for the ticked days. The platform doesn't propose one of them: neither is chosen at first, and the button is inactive until one is.

## Closing

A dialog: period, heat, closing readings, number of estimated and typed days, empty contract data, and what follows: "После закрытия цифры не меняются. Если показания изменятся, понадобится исправленный журнал." "Закрыть и сделать журнал". If the figures changed meanwhile, the dialog says so and shows the new ones. Afterwards the page shows the journal being made, for a few seconds.

## Correcting a closed period

If a period has open corrections, its page opens with them: "Показания изменились после закрытия". A table shows, for each changed day and each changed total, "Было", "Стало" and the difference, and where the new value came from. Below: which later periods will need a further journal too. The button is "Закрыть заново"; the text beside it says whether the new journal takes the place of the old one or stands beside it.
