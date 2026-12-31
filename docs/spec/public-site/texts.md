# Texts of the public pages

Summary: every sentence of the first page and of the prices, and for the other pages their headings with what each part has to say and where it comes from.
Read this when: you write or change a public page, or check whether a claim on one may be made.

They speak [as the product does](../working-pages.md#how-it-speaks): "вы", short sentences, no exclamation marks. Wording is my own choice and the owner's to change; a claim about the product or the law is not wording and needs its source. `{product}` is the name of the product, `{…}` other values that come from the server or from `expected/site.json`.

## The first page

What scenes 1 and 2 borrow from the product, such as the heads of the table, marks, buttons and states, is the text of [the page of the month](../many-buildings.md#the-page-of-the-month) and changes with it.

| Part | Text |
| --- | --- |
| 1, headline | Из архива прибора — в журнал учёта тепла |
| 1, sentence | Загрузите файл теплосчётчика. Платформа найдёт прибор, проверит показания и сделает журнал для поставщика в PDF и Excel. |
| 1, button; beside it | Попробовать бесплатно; 30 дней, один дом, без карты |
| 1, above the window | Это работает: проверьте значение, закройте периоды и посмотрите журнал. At the right: Дома и числа выдуманы |
| 1, under the month | {n} домов, срок журналов {due_date}; Читаем архивы: {n} из {all}; {all} домов: {n} можно закрыть, {k} ждёт решения; {all} домов: все можно закрыть; Готово: {d}, можно закрыть: {n}, ждёт решения: {k} (without the parts that are 0); Готово: {all} журналов. Срок {due_date} |
| 1, primary button | Загрузить архивы \| Читаем архивы \| Закрыть периоды: {n} \| Проверить значение \| Посмотреть PDF |
| 2, headline | Как проходит месяц |
| 2, step 1 | **Загрузите архивы.** Все файлы сразу. Каждый сам найдёт свой дом: по номеру прибора внутри, а не по названию. |
| 2, step 1, files | {address}, {n} день \| {n} дня \| {n} дней, принят; № {serial} нет в списке; Добавить прибор; Новый дом |
| 2, step 1, a file of one's own | Здесь файл не читается. Загрузите его в пробном периоде: 30 дней бесплатно |
| 2, step 2 | **Проверьте показания.** Платформа читает каждую строку и показывает, где показания не могут быть верными. |
| 2, step 2, the rows | {n} строки не прочитаны; Загрузите исправленный файл или введите значения вручную, иначе эти дни войдут в журнал как расчёт.; Объём в подаче: не число; Температура подачи {v} °C, ожидается до 150; Температура обратки: пусто; Загрузить исправленный файл; Ввести вручную. Then: Показания есть за все дни; Показания за эти три дня приняты и войдут в журнал.; in a row Показания приняты with принята, or the typed value, such as Объём в подаче {v} м³, with вручную; Вернуть как было |
| 2, step 3 | **Передайте журнал.** Последние дни ещё не пришли? Платформа рассчитает их и отметит в журнале. Отправьте PDF или Excel поставщику и отметьте отправку. |
| 2, step 3, the journal | Журнал за {month}; готов, не отправлен; отправлен {day}; Отметить отправку; Снять отметку; Посмотреть PDF; PDF для печати и подписи, Excel, если просят файл. |
| 2, step 4 | **Уточните последние дни.** Когда придут настоящие показания, закройте месяц заново: рядом с отправленным журналом появится исправленный. |
| 2, step 4, the chart | {address}, тепло за {month}; Гкал в день; Загрузить показания; Журнал отправлен {day}, два последних дня в нём рассчитаны. Then: Закрыть заново; Пришли показания за {days}: нужен исправленный журнал. At the end: Вернуть как было; Исправленный журнал № 1 готов. Прежний остался как был |
| 3, first card | **Пять домов или триста.** Месяц начинается с того, что требует решения. Остальное видно и не мешает. {month}, {n} домов: Нужно решение, Ждут показаний, Готово; и ещё {n} |
| 3, second card | **У каждого числа есть история.** Из какой строки файла оно пришло, кто его исправил и почему. |
| 3, third card | **Срок не пройдёт незаметно.** За два дня до срока придёт письмо с домами, по которым журнала ещё нет. The letter is the one of [the reminder](../told-unasked.md#the-reminder-before-the-date) |
| 4, headline | Почему этому можно доверять |
| 4, first | **Данные в России.** Серверы и копии находятся в России. |
| 4, second | **Отправленное не меняется.** Исправление — это новый журнал рядом с прежним. |
| 4, third | **Всё можно забрать.** Показания, файлы и журналы скачиваются одним архивом, и после окончания подписки тоже. |
| 4, fourth | **Вы знаете, с кем имеете дело.** {seller}, ИНН {inn}. |
| 5, headline | Цена за дом или за прибор |
| 5, what is counted | Что считать; Дома: {amount} ₽ в месяц, {amount} ₽ в год за дом; Приборы: {amount} ₽ в месяц, {amount} ₽ в год за прибор |
| 5, how many, how long | Сколько и на какой срок; Домов \| Приборов; Срок; Год, дешевле на {n} месяца; Месяц |
| 5, the sum | Сколько это стоит; {n} домов × {amount} ₽; Сотрудники, журналы, исправления входят; В месяц \| В год; Попробовать бесплатно; 30 дней, один дом, без карты |
| 5, no price is set | Напишите нам, и мы назовём цену |
| 6, headline of the questions | Частые вопросы; Не нашли ответа? Напишите нам |
| 6, end | Сделайте следующий журнал здесь; Попробовать бесплатно; 30 дней, один дом, без карты |
| foot, theme | Светлая; Тёмная |

The questions, which open on the page and are in the HTML in full:

| Question | Answer |
| --- | --- |
| Мой теплосчётчик подойдёт? | Сейчас читаются посуточные архивы Эльф-03 в CSV, XLS и XLSX. Другую модель мы настроим по образцу вашего файла: загрузите его, файл подождёт. |
| Примет ли журнал поставщик? | Сейчас есть одна форма: журнал учёта тепловой энергии с суточными строками, итогами, показаниями на начало и конец и подписями. Посмотрите её на странице «Журнал учёта» и сравните со своей. Если поставщик ждёт другую, пришлите образец, мы её настроим. Рассчитанные дни отмечены; как поставщик к ним относится, спросите у него. |
| Что будет со старыми журналами? | Их можно загрузить к дому и хранить как файлы. Учёт продолжится с последних показаний. |
| Нужно ли что-то устанавливать? | Нет. Всё работает в браузере, на телефоне можно посмотреть месяц и отметить отправку. |
| Что останется, если перестать платить? | После оплаченного срока ещё 14 дней работает всё. Потом данные можно смотреть и скачивать, но не менять. |

The first answer follows the list of models: when a profile is published with the product, its name is added here and at `/pribory/`.

## Prices

| Part | Text |
| --- | --- |
| headline | Цены |
| what is counted, how many, how long, the sum | the texts of scene 5. All four prices stand there in the two choices, so there is no table |
| a price that isn't set | Напишите нам, и мы назовём цену |
| no prices came, or no script | Сейчас цены не видны. Обновите страницу или напишите нам: {support_email} |
| trial | Первые 30 дней бесплатно: один дом, без карты |
| Что считается | Считаются дома или вводы, которые сейчас в работе. То, что в архиве, не считается. Замена прибора на том же вводе ничего не стоит. |
| Что входит | В каждую подписку входит всё: then a list with ticks: Любое число сотрудников до 200; Загрузка архивов; Журналы; Исправления; Полная выгрузка |
| Как проходит срок подписки, a drawing of the term | При оплате картой. Дома, которые вы оплатили сразу; Добавленный дом. Начало срока; Добавили дом: Оплата за оставшиеся дни; За три дня: Письмо: сумма и дата; Конец срока: Продление |
| Добавить дом | Добавить дом можно в любой день: заплатите только за оставшиеся дни срока. |
| Продление | Подписка на карту продлевается сама: галочка стоит с самого начала. Её можно снять при оплате или позже, в любой момент до списания. За три дня мы пришлём сумму и дату. |
| Оплата | Картой на сайте или по счёту от организации. Чек придёт на почту. |
| Возврат | Оплаченный срок действует до конца, деньги за него не возвращаются, кроме случаев, которые требует закон. Подробнее в оферте. |
| Если перестать платить | the answer to the last question of the first page |

Sources: D-05, D-23, D-26 to D-28, D-36 to D-38 and [Subscription](../modules/accounts/subscription.md). "Included" is C-01 to C-21.

## What the other pages say

Each row is a part of its page. The builder writes it out in the words of its source and adds no claim. Points of the methodology are quoted only as far as [evidence.md](../../discovery/evidence.md) and [Numbers](../numbers.md#lost-hours-and-the-suppliers-figure) quote them; anything more has to be read in the order itself first (99/пр), and the article links to it.

### `/vozmozhnosti/`

"Возможности". Headline: "Как проходит месяц".

| Part | Says | From |
| --- | --- | --- |
| Загрузите архивы | many files at once, each finds its meter by the serial number, the same file twice changes nothing | [Many buildings](../many-buildings.md#many-files-at-once) |
| Проверьте то, что требует решения | what is checked, with two examples; a change of mode raises no alarm; a day can be typed with a reason | C-07, C-08 |
| Пропущенные дни рассчитаны и отмечены | each is the mean of the last three full days, never without a mark | [Days without readings](../numbers.md#days-without-readings) |
| Назовите причину потерянных часов | the heat was off, or the meter failed; what each does | [The cause](../hard-months.md#the-cause-of-lost-hours) |
| Закройте период и скачайте журнал | PDF and Excel in the form of the heat journal. That it is the only form so far is said here too | C-13, C-14 |
| Показания изменились: исправленный журнал | the sent one stays | C-15 |
| Для организации | roles, several organisations, messages before the due day, record of changes, access for support only when it is opened | [Access](../access.md), [What people are told](../told-unasked.md) |

### `/pribory/` and `/pribory/elf-03/`

| Part | Says | From |
| --- | --- | --- |
| Поддерживаемые модели | a table: model, archive, formats | the published profiles that ship |
| Другой прибор | what a file needs: one row per day with date, heat, volumes, temperatures and hours; upload it, it waits; we set it up without a new program | [What a profile has to be able to say](../new-meter.md#what-a-profile-has-to-be-able-to-say) |
| Эльф-03: что в архиве | each column that is read, with its unit and its name on the form; the columns that aren't read | [profile](../month.md#reading-the-file) |
| Эльф-03: коды | the four codes seen with their texts, and that their meaning is ours to confirm | [glossary](../../discovery/glossary.md#status-codes-seen) |
| Эльф-03: даты | month before day in the file, and how one tells | [Dates in either order](../month.md#reading-the-file) |

How the archive is taken out of the device is not known to us. The page says it only after somebody who does it has told us; until then the part is missing.

### `/zhurnal-ucheta-tepla/`

"Журнал учёта тепловой энергии". First paragraph: Журнал — это сведения за месяц, по которым поставщик выставляет счёт за тепло дома. Одна строка — одни сутки, внизу итоги и показания на начало и конец.

| Part | Says | From |
| --- | --- | --- |
| Форма целиком | the made-up month in the whole form: head, settings of the meter, readings, days, signatures, the box of point 61. Each column is explained at a touch: "Нажмите на столбец, чтобы узнать, что в нём.", where the form is wider than the window "Форму можно двигать вбок.", and then "Данные выдуманы." The slips of the pen that the printed form keeps are corrected here, because a visitor would take them for ours | [What stands in each cell](../printed-journal.md#the-form) |
| Столбцы | what each is, its unit, and its name in the archive of the Эльф-03, or "Считается", or for НС "Нет в архиве"; which totals are means; the ones that usually stay empty, by name only until a supplier says what they are | [glossary](../../discovery/glossary.md) |
| Показания на начало и конец | opening plus the days is closing, and the next month begins there | I-04 |
| Где чаще всего ошибаются | the five mistakes, each with a clip of the form, at most two sentences and a link: copied days, empty rows in means, hours lost shown as 0, m³ as tonnes, rounded readings. "Чаще всего" is not claimed: it says "Что стоит проверить" | E-01, E-03, E-05, E-06, E-08 |

### `/spravka/`

Each article: the answer in its first paragraph, "Обновлено {date}" with the [day of its last change](search.md#what-every-page-needs), then an example in figures ("Дом и числа выдуманы."), then how one does it by hand, then one sentence on what the platform does. The list of its parts is called "На этой странице".

| Article | First paragraph | Then | From |
| --- | --- | --- | --- |
| Нет показаний за последние дни | Если архив сняли до конца периода, за последние дни показаний нет. Их можно рассчитать, но в журнале должно быть видно, что это расчёт. Когда показания появятся, разницу нужно исправить. | why it happens; the example; what happens if one just copies the rows | [A day without readings](../numbers.md#days-without-readings), E-01, E-02. That the estimate is a mean of three days is our rule until a supplier confirms it (D-16), and the article says so |
| Пункт 61 | Корректировка добавляет тепло за часы, когда прибор не работал, а тепло шло. Если тепло было отключено, добавлять нечего. | the formula of the form; the example with both causes; the limit of 360 hours and the supplier's figure | [Lost hours](../numbers.md#lost-hours-and-the-suppliers-figure), D-18, D-42. Which hours count as which is our reading until a supplier confirms it (Q-05), and the article says so |
| Кубометры и тонны | Теплосчётчик измеряет объём, а в форме стоит масса. Кубометр горячей воды весит меньше тонны: при 76 °C около 974 кг. | the density table; the example for one day; how to go on after an old journal with m³ | [Mass](../numbers.md#mass), D-19. The figure in the first paragraph comes from `expected/density.json` |
| Средняя температура | Среднюю температуру считают по-разному. Мы берём простую среднюю за дни, в которые прибор работал и есть показания. Пустая строка, посчитанная как ноль, занижает среднюю при любом способе. | the example with and without empty rows; how to write the formula in Excel (`СРЗНАЧЕСЛИ`) | [Totals, means and the carry-over](../numbers.md#sums-and-means), D-34, E-03. The article says that this is our rule until a supplier confirms it, that point 20 of the methodology weights by mass, and that one should ask the supplier which mean they expect (Q-21) |
| Замена или сброс прибора | Запишите последний полный день старого прибора и показания нового на начало. Дни между ними не считаются. | the example; two journals in one month; the tonnes begin at 0 | [A meter that is replaced or reset](../hard-months.md#a-meter-that-is-replaced-or-reset), D-35 |

The first article has the parts "Почему их нет", "Как рассчитать", "Если просто скопировать строки", "Что делает платформа", "Откуда это"; the others are divided in the same way. "Откуда это" says what is law, what is only our rule and whom to ask, and ends with "Пример посчитан по тем же правилам, по которым считает платформа." At the end of every article "Читайте также" with three links, and before it: "Это объяснение, а не юридическая консультация. Порядок расчёта согласуйте с поставщиком тепла."

### Legal texts

"Публичная оферта", "Политика обработки персональных данных", "Согласие на обработку персональных данных". Below the headline "Редакция от {date}", before it "Черновик" as long as the lawyer's text is missing; and after it the link "Прежние редакции", which leads to the end; then "Содержание", the numbered text, and "Прежние редакции" with a link to each. Without an earlier one the link and that part are missing.

### `/kontakty/` and 404

| Part | Text |
| --- | --- |
| headline | Контакты |
| seller | {seller}, ИНН {inn}, ОГРН {ogrn}, {address} |
| support | Почта {support_email}, телефон {phone}. Отвечаем в рабочие дни. |
| 404, headline; sentence | Страница не найдена; Возможно, адрес изменился. Начните с главной или со справки. |
