# Full download

Summary: how the ZIP file with everything of an organisation is made, and the names and columns inside it.
Read this when: you change the download, or store something in any module that an organisation has to be able to take out.

A rule without a source is my own choice.

## How it is made

C-21: one ZIP file with everything of an organisation, for any member, also after the subscription lapsed or the organisation was closed. Email addresses of members are in it only if an administrator asked for them; open invitations are not in it.

1. The member asks. `accounts` stores the `export` in the state `received` and publishes `accounts.export_requested.v1`. An export belongs to the one who asked: nobody else sees or fetches it, because it may hold addresses. While theirs is being made, asking again returns it.
2. Each of the other four modules hands over its files with `accounts.add_export_files`, at most 20 MB a call, and says which call is its last: `metering` a CSV of all readings with all revisions for each metering point, and its record; `ingestion` the uploaded files, a list of imports and its record; `periods` the statements as JSON, the closing days and its record; `journals` every journal in both formats, the old journals, suppliers with due days, contract data and its record. `accounts` adds buildings, members and its own record.
3. When all have finished it is `ready`. The download reads the files one after another from the database, so its size does not matter to memory. It can be fetched for 7 days, then the copy is deleted. If a module fails eight times, the export is `failed` and may be asked for again.

The tables are `export` (`with_addresses boolean`, `state` (`received`, `ready`, `failed`), `handed_over text[]`: the modules that have finished, `ready_at?`, `delete_after`; `created_by` is who asked) and `export_file` (`export_id`, `module`, `path text`, `bytes`), both of the kind `organisation`. They are deleted by the consumer `accounts.daily`, which listens to `accounts.day_started.v1` like every work inside one organisation. Names and folders inside the ZIP are in [What is inside](#what-is-inside).

## What is inside

One ZIP, `<organisation> <day>.zip`. Characters that file systems refuse become `_`. Lists are CSV with `;`, a decimal comma and a mark for UTF-8 at the beginning, so that Excel opens them; days are `22.10.2026`, moments `22.10.2026 14:05` in the organisation's time zone, yes and no `да` and `нет`. A folder has the name that the building or point has when its module hands over the files.

| Path | From | Columns or content |
| --- | --- | --- |
| `Прочтите.txt` | `accounts` | the text below |
| `Дома.csv` | `accounts` | `Адрес;Название;В архиве с` |
| `Участники.csv` | `accounts` | `Имя;Роль;С;По`, everybody who is or was a member, and `Почта` if an administrator asked for it |
| `Последние дни периодов.csv` | `periods` | `Адрес;Последний день периода;Установлен;Кто`, every one there ever was |
| `Поставщики.csv` | `journals` | `Адрес;Поставщик;Форма;Срок` |
| `<address>/Договорные данные.csv` | `journals` | `Ввод;Поле;Значение;Введено;Кто`, every value there ever was |
| `<address>/<point>/Приборы.csv` | `metering` | `Модель;Заводской номер;День показаний на начало`, the opening readings, `Где сняты;Последний день` |
| `<address>/<point>/Показания.csv` | `metering` | `День;Версия;Учитывается;Источник;Файл;Строка;Кто;Когда;Причина`, one column for each quantity such as `Тепло, Гкал`, and `Коды`: every revision of every day. `Файл` is the number in `Файлы.csv` |
| `<address>/<point>/Расчёты/` | `periods` | the statements as JSON, `<first day>–<last day> <version>.json` |
| `<address>/<point>/Журналы/` | `journals` | every journal in both formats, and `Журналы.csv`: `Первый день;Последний день;Исправленный;Отметка;День;Причина;Кто;Когда;Файл`, one row for each mark |
| `<address>/Старые журналы/` | `journals` | the files as they came |
| `Файлы/<year>-<month>/` | `ingestion` | uploaded files as they came, and in `Файлы/` the list `Файлы.csv`, whose `Номер` is the import's id: `Номер;Название;Загружен;Кто;Состояние;Заводской номер;Первый день;Последний день;Файл в выгрузке` |
| `История/<module>.csv` | each | `Когда;Кто;Действие;Причина;Было;Стало`, with the action's code and the values as JSON; from `accounts` also `Поддержка.csv` with the uses of support |

> Все данные организации «{organisation}» на {date}, {time}.
>
> Тепло — в Гкал, объём — в м³, масса — в тоннах, температура — в °C, время — в часах. Таблицы открываются в Excel. В «Показаниях» есть каждая версия каждого дня; «да» в графе «Учитывается» стоит у той, которая действует сейчас. Что вошло в каждый журнал, записано в папке «Расчёты».
