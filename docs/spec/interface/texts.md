# Texts

Summary: how the interface speaks, and its Russian texts on the page: states, strips, sentences, empty pages, hints, and what follows from an action that can't be undone.
Read this when: you add a state or a dialog, or need the exact words of one.

Elsewhere stand: the text of an error code in the `api.md` of its module, a label on the page beside it in the documents of this folder, [messages and mail](../modules/accounts/messages.md#texts), [the record of changes](../modules/accounts/record-of-changes.md#sentences), [the printed form](../modules/journals/form.md#the-second-sheet).

The texts live in `frontend/src/shared/i18n/ru/<module>.json`, a code under its own name; `make gen-check` fails if a code has none. Mails are texts of `accounts`, in `backend/internal/modules/accounts/mail/`. All wording is my own choice.

## How it speaks

- To the user as "вы", in small letters, in short sentences, without exclamation marks. First what is the matter, then what to do.
- It says "дом", "прибор", "ввод", "журнал", "поставщик" and never "объект", "сущность", "валидация", "обработка". A file is "файл", never "импорт".
- It doesn't guess a person's gender: "Закрыто: И. Петрова, 23.11.2026", not "закрыл(а)".
- `{…}` is filled in. Where a number changes the word, all three forms are given: `{n} день | {n} дня | {n} дней`.
- A part in braces with a condition, such as `{archived: …}` or `{payer: …}`, appears only then. For an error the server names the one that fits ([rule](../system/api.md#rules-for-error-data)).
- Here, a text with two sentences of which the second begins with a verb usually has that verb as its button.

## States

| Of | Texts |
| --- | --- |
| a journal | "готовится", "не получился", "готов, не отправлен", "отправлен {day}", "принят {day}", "возвращён {day}: {reason}", "заменён" |
| a period | "открыт", "закрыт", "закрыт, показания изменились" |
| a file | "читается", "принят", "ждёт решения", "не нужен" |
| the result of a file | "{n} период изменён \| {n} периода изменены \| {n} периодов изменены" for closed ones ([which](other-pages.md#files)), "{n} строк не прочитаны", "{n} проверить", each with a sign; then "{n} новых", "{n} изменены", "{n} без изменений", "{n} не учтены: есть файл новее", "{n} ждут выбора", "{n} вне работы прибора"; parts with 0 are left out |
| a subscription | "пробный период до {date}", "оплачена до {date}", "не оплачена, работает до {date}", "закончилась {date}", "нет подписки, работает до {date}" |
| a payment | "проверяем", "оплачен", "не прошёл: {reason}", "отменён", "отозван" |
| a building, point, meter | "в архиве", "только просмотр: сверх оплаченного", "работает с {day}", "работал {from} – {to}", "перерыв {from} – {to}, {n} дней" |

Under the headings of the [table of days](period.md#the-table-of-days): Тш "работал, ч", Тн "потеряно, ч", V1 "подача, м³", V2 "обратка, м³", М1 "подача, т", М2 "обратка, т", V1−V2 "разность, м³", t1 "подача, °C", t2 "обратка, °C", dt "разность, °C", Q "тепло, Гкал".

## Strips and notices

| Strip | Text | Button |
| --- | --- | --- |
| you look as support | Вы смотрите «{organisation}» как поддержка, до {date}, {time}. Каждый шаг записывается. | "Выйти" |
| closed | Организация закрыта {date}. Данные можно смотреть и скачивать до {remove_after}. | "Скачать всё" |
| lapsed | Подписка закончилась {date}. Всё можно смотреть и скачивать, но не менять. {others: Напишите администратору: {names}.} | payer "Оплатить"; administrator "Перевести на мою подписку" |
| overdue | Подписка не оплачена. Всё работает до {date}, потом останется только просмотр. | the same |
| without a subscription | the text of `accounts.no_subscription` | administrator "Перевести на мою подписку" |
| access is open | Поддержка видит эту организацию до {date}, {time}. | "Закрыть доступ" |
| new version | Вышла новая версия. | "Обновить страницу" |

Notices after success, for 5 seconds: "Файл принят", "Период закрыт, журнал готовится", "Журнал готов", "Отметка поставлена", "Отметка снята", "Приглашение отправлено", and "Сохранено" for everything else. Two notices that stand in a page:

- at the top of a closed period with an open offer: "Файл прислал другие значения, чем введены вручную: {n} день | {n} дня | {n} дней. Выберите, что верно. Если значения изменятся, понадобится исправленный журнал." with "Выбрать";
- when units are added and the next term counts the other kind: "Добавленное действует до {date}. Следующий срок уже оплачен за {counts} и остаётся как есть."

After signing up and after "Забыли пароль?" the page says, whoever asked: "Мы отправили письмо на {email}. Откройте ссылку из него."

## Consent and offer

| Where | Text |
| --- | --- |
| signing up, invitation without an account: the box, empty at first | Даю согласие на обработку персональных данных (from "согласие" on it is a link to `/soglasie/`) |
| below it, small | Как мы храним данные, написано в политике. (`/politika/`) |
| under the button to pay, also in "Добавить дома" when the card is charged | Оплачивая, вы принимаете оферту. (`/oferta/`) |
| above the form, while sign-up isn't open | the text of `accounts.not_open` |
| the box left empty, after pressing the button | Без согласия мы не можем создать аккаунт. |

The three links open in a new window, so that nothing typed is lost.

## Sentences on the pages

What the design added. Labels of one or two words are in the [approved pictures](../../design/README.md#pictures).

| Where | Text |
| --- | --- |
| period, nothing in the way | Title: Всё готово. Можно закрыть. Below: Закрытию ничего не мешает. Посмотрите, с чем уйдёт журнал: |
| … for a viewer and for support, who have no button | Title: Всё готово к закрытию. Below: Период закрывает администратор или тот, кто ведёт журналы. С чем уйдёт журнал: |
| … estimated days | {days} показаний нет, повторены {repeated}. В тепле за период это {estimated} из {heat} Гкал. |
| … empty contract data, open and in the dialog | Останутся пустыми: {fields}. |
| … with blockers | Для журнала не хватает: {fields}. Закрытию это не мешает. |
| totals before a cause is named | "зависит от причины" for the correction, "пока без корректировки" under the heat |
| journal, being made | Это займёт несколько секунд. Страницу можно закрыть. |
| … older than the readings | Он устарел: после закрытия показания изменились. |
| … that a corrected one will follow | Тепло за период: {was} → {now} Гкал. Журнал, переданный {day}, остаётся. Новый будет исправленным, № {n}. |
| … and what that does to later periods, one of the two | {period} ещё открыт: его показания на начало изменятся сами. Других исправленных журналов не понадобится. / Исправленные журналы понадобятся и за {periods}. |
| … failed | Ошибка на нашей стороне. Цифры периода сохранены. |
| … missing | Период закрыт, а журнал не сделан. |
| … marked today | Отметку поставили сегодня, её ещё можно снять. |
| … returned | Заполните договорные данные и сделайте журнал заново. Переданный останется, новый будет исправленным, № {n}. The first sentence stands there only while contract data is missing |
| … a dialog for "Возвращён", under the reason | Её увидят все, кто ведёт журналы. |
| naming a cause while one of the days has two values | За {days} ещё нужно выбрать между введённым и файлом, пока считается введённое. |
| … above the days; under "Тепло было отключено" | Больше часа потеряно в {n} днях. Отметьте дни с одной причиной. / Корректировки не будет. Тепло за период {heat} Гкал |
| split a period | Получатся два периода, у каждого свой журнал: |
| a file is read | Обычно это несколько секунд. Страницу можно закрыть, файл прочитается сам. |
| a file with refused lines | За эти дни показаний нет. Загрузите исправленный файл или введите значения вручную, иначе они войдут в журнал как расчёт. |
| a file changed a closed period | За {days} вместо расчёта пришли показания. Тепло за период: {was} → {now} Гкал. Поставщику нужен исправленный журнал. |
| a file of an unknown meter | Добавьте прибор, и файл прочитается сам. Модель и номер уже заполнены. |
| a file with one line whose date can be read both ways | В файле одна строка, в ней написано «{text}». |
| entering a day by hand, a cell of the file is unreadable | В файле за этот день не читается {column}: «{text}». Остальные значения взяты из него. |
| files dragged over the page | Отпустите файлы, чтобы загрузить |
| add a building | Каждая часть сохраняется отдельно. Прибор и поставщика можно добавить позже. |
| reset of a meter, the choice | Номер прежний, накопленные показания начались с меньших чисел |
| taking a reset back | Прибор № {serial} снова станет работающим с {day}, периоды после {day} будут построены заново. Пропадут: {what}. |
| moving a building's closing day | Сейчас периоды заканчиваются {n}-го. |
| closing several periods, one failed | Не закрыт: {text of the code} |
| … while it runs; at its end | Готово {n} из {m}. Не уходите со страницы. / Готово {n} из {m}. Журналы делаются, ждать их не нужно. |
| organisation, above "Подготовить выгрузку"; when it is ready | Архив со всеми показаниями, журналами и файлами. Когда он будет готов, мы напишем, и его можно будет скачать 7 дней. / Выгрузка от {date} готова, хранится до {date} |
| organisation, above "Закрыть организацию" | Вернуть её будет нельзя. Данные можно будет смотреть и скачивать ещё 3 года. |
| roles, under each in the invitation | administrator: Всё, и ещё дома, участники, поддержка, закрытие организации. Keeper: Файлы, показания, закрытие периодов, журналы. Viewer: Видит и скачивает, ничего не меняет |
| own switch for mails | Присылать мне письма о работе: сроки, пропавшие показания, исправления |
| open an access for support | Поддержка сможет смотреть и скачивать, но не менять. Каждое действие видно в разделе «Поддержка». Under the note: Её увидят поддержка и другие администраторы. |
| payment being checked | Title: Проверяем оплату. Below: Обычно это меньше минуты, страницу можно закрыть. |
| payment, done; left open | Оплата получена: {sum} ₽. {what} до {date}. Чек появится здесь, когда его сделает банк. / Предыдущая оплата не завершена. {what}, {sum} ₽. Продолжите её или начните заново. |
| more buildings, fewer buildings | Дом можно добавить, как только оплата пройдёт. / Сейчас занято {n}. Отметьте {m}, которые останутся доступны. Остальные {k} можно будет только смотреть и скачивать. Выбор можно менять до {date}. |
| recording a payment by invoice | Срок сам не продлится. Платёж увидят плательщик и администраторы. |
| name in the account | Так вы подписаны в истории и журналах. |
| new password | На других устройствах вы выйдете из системы. |
| password forgotten | Пришлём ссылку, по которой можно задать новый. |
| letter sent | Письма нет? Посмотрите в спаме или отправьте ещё раз. |
| not found, under the title | Её нет, или у вас нет к ней доступа. |
| part of the system is down | Эта часть системы сейчас недоступна. {what works, what doesn't}. Попробуйте через несколько минут. |
| no connection; saving failed | Нет соединения. Введённое сохранится. / Не удалось сохранить. Попробуйте ещё раз. |
| leaving with unsaved changes | Уйти со страницы? Введённое не сохранено. "Уйти", "Остаться" |
| profile, choosing a column | Выбрано поле {field}. Щёлкните заголовок его столбца. Complete: Чтобы изменить поле, выберите его и щёлкните заголовок столбца. |
| profile, under the sample | Строки 1–{n} из {m}, столбцов {k}. Таблица листается вбок. |
| profile, a field without a column; before the trial | Не хватает: {field}. Без этого поля нельзя сделать журнал. / Заполните все поля и нажмите «Проверить на образце». Здесь появятся дни, значения и коды, как их прочитает платформа. |
| profile, beside its buttons while they are inactive | Не хватает: {fields} |
| form, beside its buttons while they are inactive | Сначала исправьте файл |
| form, before the trial | Появятся здесь, когда форма пройдёт проверку: три выдуманных периода, каждый в PDF и Excel. |
| form with a field nobody knows | Ячейка {cell}: неизвестное поле {name}. Исправьте файл и загрузите его ещё раз. |
| trial of a form | Три выдуманных периода. Реальных данных здесь нет. |

## Empty pages

The first sentence is the title and stands without its full stop, as in DTF; the rest stands below it.

| Page | Text | Button |
| --- | --- | --- |
| month without buildings | the [first steps](month.md#the-first-day) | |
| a group of the month | В этой группе пусто. | |
| a month before the first period | Учёт начинается с {month}. | "Открыть {month}" |
| files | Сюда попадают архивы приборов. Перетащите файлы или выберите их. | "Загрузить файлы" |
| buildings | Добавьте первый дом, чтобы начать. | "Добавить дом" |
| a building without a closing day | Чтобы появились периоды, укажите их последний день, например 23. | "Указать день" |
| a point whose periods are not made yet, although the building has a closing day | Периоды строятся, это займёт несколько секунд. | |
| suppliers | Поставщик определяет форму журнала. Без него берётся стандартная. | "Добавить поставщика" |
| old journals | Здесь можно хранить журналы, сделанные до платформы. | "Загрузить" |
| access for support | Поддержка видит данные, только пока вы открыли доступ. | "Открыть доступ" |
| record of changes, messages, payments | Записей пока нет; Новых сообщений нет; Платежей ещё не было | |
| search | По запросу «{text}» ничего нет. | |

## Hints beside fields

| Field | Hint |
| --- | --- |
| closing day of a building | Обычно с 23 по 25. Смотрите договор: в этот день заканчивается каждый период. |
| opening day | Последний день старого журнала. Новый период начнётся на следующий день. |
| opening readings | Из старого журнала в Excel, строка «на конец»: тепло — P10, подача — F10, обратка — G10, часы — S10. Подача и обратка там стоят под заголовком «тонны», но это кубометры: так и вводите. |
| where they were read | Например: журнал за сентябрь, табло прибора. Попадёт на первый журнал. |
| last day of the old meter | Последний день, который старый прибор отработал целиком. |
| due day | День месяца, к которому поставщик ждёт журнал. За два дня мы напомним. |
| supplier's heat | Цифра и название документа, в котором она стоит. |

## Before something that can't be undone

| Action | Text of the dialog | Button |
| --- | --- | --- |
| Close a period | После закрытия цифры не меняются. Если показания изменятся, понадобится исправленный журнал. | "Закрыть и сделать журнал" |
| Mark as sent | Период: {period}. Журнал передан поставщику {day}. Снять отметку можно только сегодня, потом журнал останется таким навсегда. | "Отметить" |
| Make a journal again | {not sent: Новый журнал заменит прежний, который ещё не передан.}{sent: Журнал, переданный {day}, остаётся. Новый будет исправленным, № {n}.} | "Сделать заново", or "Закрыть заново" |
| Archive a building or point | Он уйдёт из обзора и перестанет считаться в подписке. Показания и журналы останутся. Вернуть можно, если в подписке есть место. | "В архив" |
| Remove a member | {name} сразу потеряет доступ. Сделанное останется в истории под этим именем. | "Удалить из организации" |
| New closing day | Текущий период закончится {day}, как раньше. Дальше: {period_1}, {period_2}. / Все периоды дома будут построены заново. Перенесённые концы и разделения пропадут. | "Изменить день" |
| Replace or reset a meter | Период {period} закончится {last_day}. {gap: Перерыв {gap}: {n} дней без журнала. }Новый период начнётся {first_day}.{closed: Журнал за {period} придётся исправить.} | "Записать замену" |
| Correct the opening day | Все периоды прибора будут построены заново, первый начнётся {first_day}. Перенесённые концы и разделения пропадут. | "Изменить день" |
| Correct a serial number under which files were read | Файлы с № {old} сняты с другого прибора. {n} дней из них перестанут учитываться здесь, а файлы будут прочитаны заново.{closed: Журналы за {periods} придётся исправить.} | "Исправить номер" |
| Take a replacement back | Прибор № {serial} снова станет работающим, периоды после {day} будут построены заново.{lost: Пропадут: {moves and splits}.}{typed: Введено вручную для нового прибора: {n} дней, они перестанут учитываться.} | "Отменить замену" |
| Close the organisation | Вернуть её будет нельзя. Все, кроме администраторов, сегодня потеряют доступ. Данные можно смотреть и скачивать до {date}, потом они удаляются навсегда. Under the name: Введите название целиком: {name} | "Закрыть навсегда" |
| Remove the account | Почта, пароль и карта будут стёрты. Ваше имя останется в истории организаций. {payer: Оплаченное действует до {date}, продления не будет.} | "Удалить аккаунт" |
| Stop covering an organisation | Через 14 дней в «{organisation}» останется только просмотр, если её не переведут на другую подписку. | "Больше не оплачивать" |
| Withdraw a profile or form | Новые файлы этого вида будут ждать. / Форму больше нельзя выбрать, у кого она есть, тому она служит дальше. | "Отозвать" |
