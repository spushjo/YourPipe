# The other pages

Summary: files, buildings and meters, the organisation, the subscription, signing in, the pages for platform administrators, and where smaller actions are.
Read this when: you design or build one of these pages, or look for the place of an action.

What surrounds every page is in [The frame](frame.md).

## Files

`/o/<id>/files`, and one import at `/o/<id>/files/<id>`. Journeys 1 and 4; C-05, C-06.

- **List:** file, when and by whom, building and meter if found, days, state, and the result, one line for each number: what needs a person first, with its sign, then "29 новых, 2 без изменений". The changed periods come from `GET /periods/corrections`: a period counts for a file that brought new or changed values if one of its differing days lies between the first and last day of the file, for the same point. So the line says what is still open and is gone once the period was closed again. Filter "Ждут решения" with its number. "Загрузить файлы" and dropping anywhere.
- **One import, accepted:** days, numbers of each kind with links to the periods, refused lines with their number, the reason and the text of the row, and which profile read it. What needs a person comes first, in this order: a closed period whose figures changed, with "Посмотреть и закрыть заново", which opens the period; refused lines; days to check. A refused line names the column as the file does and underlines the part at fault. "Прочитать снова"; if a person chose the order of the dates, the other reading.
- **One import, waiting:** the reason in one sentence, and the button that solves it ([texts](../modules/ingestion/api.md#what-an-error-says)): "Добавить прибор" with number and model filled in, "Исправить модель", choose between two readings of the dates, "Написать нам". Every waiting file also has "Прочитать снова" and "Файл не нужен". The first 20 rows of the file are shown, so that one sees what it is.
- While it is read, the page says so and follows it. It can be left.

## Buildings and meters

`/o/<id>/buildings`, one at `/o/<id>/buildings/<id>`. Journeys 3 and 5; C-03, C-04, C-18.

- **List:** address, name, meters, supplier, due day, what is missing, locked or archived. Search; "Добавить дом". Missing can be: closing day, meter, supplier, due day, contract data that the form needs.
- **One building:**
  - address, name, closing day ("Последний день периода"), due day, supplier. A new closing day shows the next three periods before it is saved;
  - each metering point with its meter, earlier meters and gaps on a line of time; "Заменить или сбросить прибор", "Исправить данные прибора", "В архив";
  - contract data and device settings, with "Для журнала не хватает: …", and after a new meter "Прибор заменён: проверьте настройки и сохраните их";
  - periods, newest first, with state and journal;
  - old journals: upload, list, download;
  - history.
- **Adding a building** is one page in three parts, saved one after another: the building with its closing day; the meter (may be skipped); supplier and contract data (may be skipped). The opening readings have a hint for people with an Excel journal: which cell each figure stands in, that the date is the last day of the old journal, and that its "tonnes" go into the fields for volume (E-06).
- **Replacing or resetting:** first the question "Поставили другой прибор" or "Тот же прибор начал счёт заново", then dates and readings. Beside the form it shows what follows: the period that ends, the gap with its days, the new first period. "Отменить замену" takes one back that was a mistake, as long as [nothing rests on it](../modules/periods/closing.md#a-meter-that-is-replaced-or-reset).

## Organisation

`/o/<id>/organisation`, with tabs. C-02, C-21, C-22.

| Tab | Content |
| --- | --- |
| "Общее" | name, time zone, the full download, closing the organisation. For administrators who don't pay for it: paid number, used units and date, who pays, and "Перевести на мою подписку" |
| "Участники" | members with role, invitations, the own switch for mails about work, "Выйти из организации" |
| "Поставщики" | the list with form and number of buildings; add, rename, another form, archive |
| "Поддержка" | open an access (days, note), end it, the list of its uses: when, who, and what was opened or downloaded, in words ([labels](../modules/accounts/record-of-changes.md#where-support-has-been)) |
| "История" | record of changes: who, when, what, before and after; filter by building and person. Each module's part is loaded for itself and sorted into one list by time |

## Subscription

`/subscription`. Journey 3; C-20. Belongs to the user, not to an organisation.

- What is paid: "10 домов, оплачено до 31.12.2027", used units, the organisations it covers, renewal with date and amount, the card's last digits, payments with receipts.
- **Paying** (`/subscription/pay`): buildings or meters, number, month or year. Beside it the amount, the days it covers, the used number of both kinds, and which units would be locked. The amount comes from the server. A ticked box "Продлевать автоматически". Then "Оплатить картой", under it the sentence on the [offer](texts.md#consent-and-offer) with its link, and in small type "Нет карты? Напишите нам, выставим счёт".
- After the provider's page: "Проверяем оплату", then the result. While a payment is open: "Продолжить оплату", "Начать заново".
- "Добавить", "Уменьшить при продлении" with the choice of what stays, "Отключить продление", "Удалить карту".
- Whoever has none, and is an administrator, finds the way to one in their organisation under "Общее".

## Account and signing in

Sign in, sign up (name, email and the box for the [consent](texts.md#consent-and-offer), then the password after the letter), forgotten password, new password, accept an invitation (for a new account with the same box): each one form of 400 px in the middle of the page. The name of the product leads to the public first page. `/account`: name, email, password, open sessions, theme, removing the account. C-01.

## For platform administrators

- **"Приборы"** (`/admin/devices`): models with their other names; for each the versions of its profile with state and use. The **profile page** has the sample at the left, as rows of cells, and the fields at the right: clicking a column's title in the sample puts it into the field. "Проверить на образце" shows what an import would give: number, days, values, codes, refused lines, checks. "Опубликовать" is active after a trial of exactly this version. C-23.
- **"Формы"** (`/admin/forms`): templates with versions; upload the workbook, fields, "Проверить" gives PDF and Excel of the three made-up journals, "Опубликовать". C-24.
- **"Оплаты"** (`/admin/payments`): four prices with history; find a payer by email, see their terms and payments; enter an invoice; note a refund; have the bank asked about a payment without a result, or settle it by hand. C-25.
- **"Доступы"** (`/admin/support`): organisations that opened access, with note and end; "Войти".

## Where smaller actions are

| Action | Where | Label |
| --- | --- | --- |
| Move the end of a period, undo it; split, undo it | period, "Ещё" | "Перенести конец", "Вернуть конец"; "Разделить", "Соединить части" |
| Take a typed value back | the day | "Убрать введённое" |
| Change or take back the supplier's heat | period, totals, beside the figure | "Изменить", "Убрать" |
| Take a mark back | period, beside the newest mark | "Снять отметку" |
| Add a second metering point; rename or archive one | building, below and beside the points | "Добавить ввод"; "Переименовать", "В архив" |
| Restore a building or point | its page, in the strip that says it is archived | "Вернуть из архива" |
| Take a replacement back | building, line of time, beside the newest replacement | "Отменить замену" |
| Hide an old journal | building, in the list | "Скрыть" |
| Leave an organisation | organisation, "Участники" | "Выйти из организации" |
| Stop covering an organisation | subscription, beside its name | "Больше не оплачивать" |
| Swap kept and locked units | subscription, while it is [possible](../modules/accounts/subscription.md#renewing-for-fewer-units) | "Выбрать, что оставить" |
| Withdraw an invoice; ask the bank; settle by hand | "Оплаты", beside the payment | "Отозвать счёт"; "Спросить банк"; "Оплачен", "Не прошёл" |
