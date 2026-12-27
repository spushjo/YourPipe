# journals: requests and errors

Summary: every request of `journals`, and what each error holds and says.
Read this when: you add or call a request of `journals`, or need an error code or its Russian text.

Conventions are in [API](../../system/api.md). `journals` offers no operation to other modules.

## Requests

| Request | Who | Does | Codes |
| --- | --- | --- | --- |
| `GET /journals/overview?organisation_id=&month=&group=&search=&supplier_id=` | AKV | the round of a month ([rule](../../interface/month.md#the-page-of-the-month)): the number in each group; and of the group its periods with building, point, meter, days, state, blockers, `fingerprint`, heat, whether it has open corrections or an open offer, numbers of missing, estimated, typed and suspicious days, due date and the newest journal with its state. The numbers follow supplier and search, which looks into address, name and serial number. Without `month` it takes [the one to start with](../../interface/month.md#the-page-of-the-month) and says which; `first_month` is the earliest that has a period. Without `group` it takes the first one that has a period, and says which | |
| `GET /journals/periods/{period_id}` | AKV | what `journals` adds to the page of a period: its own blockers, contract data that is missing, supplier and due date, all journals of the period, and whether the next one takes the place of the newest or stands beside it | `periods.period` |
| `GET /journals/journals?building_id=` or `?period_id=` | AKV | journals with their marks | |
| `POST /journals/journals` | AK | id, period, `fingerprint`, which may be left out for a closed period without open corrections; closes the period and makes its journal, or [makes it again](making-and-sending.md#making-a-journal-again); 202 | `periods.period`, the blockers of `periods` and `journals`, `periods.changed`, `periods.nothing_to_correct`, `being_made`, `nothing_new` |
| `GET /journals/journals/{id}`; `GET /journals/journals/{id}/files/{format}` | AKV | state, marks, contract data, for a corrected journal [what changed](form.md#what-changed) since the last one that was sent; the file | `journal`, `not_ready` |
| `POST /journals/journals/{id}/marks` | AK | id, state (`sent`, `accepted`, `returned`), day, reason for `returned` | `journal`, `not_ready`, `outdated`, `mark`, `on_day` |
| `POST /journals/journals/{id}/marks/taking-back` | AK | id, reason | `journal`, `mark` |
| `GET /journals/suppliers?organisation_id=`; `POST /journals/suppliers`; `PATCH /journals/suppliers/{id}`; `POST /journals/suppliers/{id}/archiving` | AKV; AK | id, organisation, name, template | `supplier`, `template` |
| `GET /journals/building-suppliers?organisation_id=` | AKV | for each building supplier, due day, and which needed contract data are missing | |
| `GET /journals/requisites?building_id=`; `PUT /journals/requisites` | AKV; AK | supplier, due day, and the fields of the template with their values for the building and each point, each point with `to_check` after a new meter | `accounts.building`, `supplier`, `field` |
| `GET /journals/old-journals?building_id=`; `POST /journals/old-journals`; `GET /journals/old-journals/{id}/file`; `POST /journals/old-journals/{id}/hiding` | AKV; AK | a form with id, building, note and file; the file; reason | `old_journal`, `too_large`, `old_journals_full` |
| `GET /journals/templates` | U | published templates: name and id | |
| `GET /journals/journal-templates`; `GET /journals/journal-templates/{id}`; `POST /journals/journal-templates`; `PUT /journals/journal-templates/{id}` | PA | versions; a draft, as a form with the definition as JSON and the workbook as a file, which may be left out when only the definition changes | `template`, `template_field`, `template_workbook`, `template_published` |
| `POST /journals/journal-templates/{id}/trials`; `GET /journals/journal-templates/{id}/trials/{number}/{format}` | PA | makes both files of the [three made-up journals](templates.md#making-a-new-template) and waits for them; gives one, `number` from 1 to 3 | `template` |
| `POST /journals/journal-templates/{id}/publishing`; `POST /journals/journal-templates/{id}/withdrawing` | PA | | `template`, `not_tried` |
| `GET /journals/changes?organisation_id=&building_id=&subject_id=&user_id=` | AKV | record of changes | |

## Errors

Beside the blockers: `journals.journal`, `journals.supplier`, `journals.template`, `journals.old_journal` (not found); `journals.being_made`, `journals.outdated`, `journals.nothing_new`, `journals.not_ready`, `journals.mark`, `journals.not_tried`, `journals.template_published` (conflict); `journals.on_day`, `journals.field`, `journals.template_field`, `journals.template_workbook`, `journals.too_large` (invalid); `journals.old_journals_full` (limit). The two blockers are of the kind `conflict`.

### What an error holds

| Code | `data` | Variants |
| --- | --- | --- |
| `journals.outdated` | `date`: the day on which the first correction was found | |
| `journals.mark` | `state` | |
| `journals.on_day` | `from` | |
| `journals.template_field` | `cell`, `name` | |
| `journals.template_workbook` | `what[]`, only for `contents`: some of `formulas`, `macros`, `links`, `sheets`, each with a word of its own in the texts | `contents`; `size`: above a [limit](../../operations/proxy-and-limits.md#files-from-outside); `unreadable`: no workbook |

### What an error says

| Code | Text |
| --- | --- |
| `journals.being_made` | Журнал уже готовится, это займёт несколько секунд. |
| `journals.nothing_new` | Журнал передан, и с тех пор ничего не изменилось. |
| `journals.not_ready` | Журнал ещё не готов. |
| `journals.outdated` | После закрытия изменились показания, этот журнал устарел. Закройте период заново. Если журнал передан до {date}, укажите тот день. |
| `journals.mark` | Эту отметку сейчас поставить или снять нельзя: журнал {state}. |
| `journals.on_day` | День должен быть не раньше {from} и не позже сегодняшнего. |
| `journals.field` | Такого поля в форме нет. |
| `journals.too_large`, `journals.old_journals_full` | Файл больше 20 МБ; Место для старых журналов закончилось (5 ГБ). |
| `journals.template_field` | Ячейка {cell}: неизвестное поле {name}. |
| `journals.template_workbook`, `contents` | В файле формы не должно быть: {what: формул \| макросов \| ссылок на другие файлы \| лишних листов}. |
| `journals.template_workbook`, `size`; `unreadable` | Файл формы слишком большой. Удалите лишние строки и рисунки; Файл формы не читается. Сохраните его в Excel как XLSX и загрузите снова. |
| `journals.not_tried` | Сначала проверьте эту версию. |
| `journals.template_published` | Опубликованная версия не меняется. Создайте новую. |
| `journals.journal`, `supplier`, `template`, `old_journal` | Этого здесь нет или у вас нет доступа. |
