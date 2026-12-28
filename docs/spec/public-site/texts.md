# Texts of the public pages

Summary: every sentence of the first page and of the prices, and for the other pages their headings with what each part has to say and where it comes from.
Read this when: you write or change a public page, or check whether a claim on one may be made.

They speak [as the interface does](../interface/texts.md#how-it-speaks): "вы", short sentences, no exclamation marks. Wording is my own choice and the owner's to change; a claim about the product or the law is not wording and needs its source. `{product}` is the name of the product, `{…}` other values that come from the server or from `expected/site.json`.

## The first page

| Part | Text |
| --- | --- |
| 1, headline | Из архива прибора — в журнал учёта тепла |
| 1, sentence | Загрузите файл теплосчётчика. Платформа найдёт прибор, проверит показания и сделает журнал для поставщика в PDF и Excel. |
| 1, button; below it | Попробовать бесплатно; 30 дней, один дом, без карты |
| 1, link beside | Как проходит месяц |
| 1, below the sheet | Данные выдуманы |
| 2, headline | Бросайте файлы кучей |
| 2, sentence | Каждый файл сам найдёт свой дом: по номеру прибора внутри, а не по названию. |
| 2, button; when none is left | Бросить все; Ещё раз |
| 2, below a house; once its file has come | {address}, № {serial}; {n} день \| {n} дня \| {n} дней. [In a narrow window](look.md#narrow-windows) № {serial} or its last four digits, and the rest for the last house only |
| 2, below the outline; its button; once it is a house | Нет в списке; Добавить прибор; Новый дом |
| 2, when all are thrown; after the button | Пять файлов нашли свой дом. Шестой ждёт: такого прибора в списке нет, и платформа спрашивает, а не угадывает; Все шесть файлов на своих местах |
| 2, a file of one's own | Здесь файл не читается. Загрузите его в пробном периоде: 30 дней бесплатно |
| 3, headline | Показания пришли после отправки |
| 3, sentence | Последние дни периода часто остаются без показаний: архив снимают раньше. Платформа рассчитает их и отметит в журнале, а когда придут настоящие, подготовит исправленный журнал. Отправленный остаётся как был. |
| 3, on both sides; below | Отправлен {day}; Исправленный журнал № 1; Двигайте границу: слева отправленный журнал, справа исправленный |
| 4, headline | Пять домов или триста |
| 4, sentence | Месяц начинается с того, что требует решения. Остальное видно и не мешает. |
| 4, below the piles | Данные выдуманы |
| 5, headline | Цена за дом или за прибор |
| 5, sentence | Выберите, что считать, и срок: месяц или год. |
| 5, field; result; no price is set | {counts: Сколько у вас домов \| Сколько у вас приборов}; {amount} ₽ в {length: месяц \| год}; Напишите нам, и мы назовём цену |
| 6, headline | Почему этому можно доверять |
| 6, first | **Данные в России.** Серверы и копии находятся в России. |
| 6, second | **Отправленное не меняется.** Исправление — это новый журнал рядом с прежним. |
| 6, third | **Всё можно забрать.** Показания, файлы и журналы скачиваются одним архивом, и после окончания подписки тоже. |
| 6, fourth | **Вы знаете, с кем имеете дело.** {seller}, ИНН {inn}. |
| 7, headline of the questions | Частые вопросы |
| 7, end | Сделайте следующий журнал здесь; Попробовать бесплатно |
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
| switches | За дом, За прибор; На месяц, На год |
| in the table | {amount} ₽ за дом в месяц (and the same for the other three). On a phone only the amount: the heads of row and column say the rest |
| a price that isn't set | Напишите нам, и мы назовём цену |
| no prices came, or no script | Сейчас цены не видны. Обновите страницу или напишите нам: {support_email} |
| trial | Первые 30 дней бесплатно: один дом, без карты |
| Что считается | Считаются дома или вводы, которые сейчас в работе. То, что в архиве, не считается. Замена прибора на том же вводе ничего не стоит. |
| Что входит | В каждую подписку входит всё: любое число сотрудников до 200, загрузка архивов, журналы, исправления, полная выгрузка. |
| Как проходит срок подписки, a drawing of the term | При оплате картой. Дома, которые вы оплатили сразу; Добавленный дом. Начало срока; Добавили дом: Оплата за оставшиеся дни; За три дня: Письмо: сумма и дата; Конец срока: Продление |
| Добавить дом | Добавить дом можно в любой день: заплатите только за оставшиеся дни срока. |
| Продление | Подписка на карту продлевается сама: галочка стоит с самого начала. Её можно снять при оплате или позже, в любой момент до списания. За три дня мы пришлём сумму и дату. |
| Оплата | Картой на сайте или по счёту от организации. Чек придёт на почту. |
| Возврат | Оплаченный срок действует до конца, деньги за него не возвращаются, кроме случаев, которые требует закон. Подробнее в оферте. |

Sources: D-05, D-23, D-26 to D-28, D-36 to D-38 and [Subscription](../modules/accounts/subscription.md). "Included" is C-01 to C-21.

## What the other pages say

Each row is a part of its page. The builder writes it out in the words of its source and adds no claim. Points of the methodology are quoted only as far as [evidence.md](../../discovery/evidence.md) and [Calculation](../modules/periods/calculation.md) quote them; anything more has to be read in the order itself first (99/пр), and the article links to it.

### `/vozmozhnosti/`

"Возможности". Headline: "Как проходит месяц".

| Part | Says | From |
| --- | --- | --- |
| Загрузите архивы | many files at once, each finds its meter by the serial number, the same file twice changes nothing | C-05, C-06 |
| Проверьте то, что требует решения | what is checked, with two examples; a change of mode raises no alarm; a day can be typed with a reason | C-07, C-08 |
| Пропущенные дни рассчитаны и отмечены | the last days are repeated, never without a mark | C-10 |
| Назовите причину потерянных часов | the heat was off, or the meter failed; what each does | C-11 |
| Закройте период и скачайте журнал | PDF and Excel in the form of the heat journal. That it is the only form so far is said here too | C-13, C-14 |
| Показания изменились: исправленный журнал | the sent one stays | C-15 |
| Для организации | roles, several organisations, messages before the due day, record of changes, access for support only when it is opened | C-02, C-16, C-19, C-22 |

### `/pribory/` and `/pribory/elf-03/`

| Part | Says | From |
| --- | --- | --- |
| Поддерживаемые модели | a table: model, archive, formats | the published profiles that ship |
| Другой прибор | what a file needs: one row per day with date, heat, volumes, temperatures and hours; upload it, it waits; we set it up without a new program | [What a device profile describes](../modules/ingestion/device-profiles.md#what-a-device-profile-describes) |
| Эльф-03: что в архиве | each column that is read, with its unit and its name on the form; the columns that aren't read | [profile](../modules/ingestion/device-profiles.md#the-profile-of-the-эльф-03) |
| Эльф-03: коды | the four codes seen with their texts, and that their meaning is ours to confirm | [glossary](../../discovery/glossary.md#status-codes-seen) |
| Эльф-03: даты | month before day in the file, and how one tells | [Dates in either order](../modules/ingestion/files.md#dates-in-either-order) |

How the archive is taken out of the device is not known to us. The page says it only after somebody who does it has told us; until then the part is missing.

### `/zhurnal-ucheta-tepla/`

"Журнал учёта тепловой энергии". First paragraph: Журнал — это сведения за месяц, по которым поставщик выставляет счёт за тепло дома. Одна строка — одни сутки, внизу итоги и показания на начало и конец.

| Part | Says | From |
| --- | --- | --- |
| Форма целиком | the made-up month in the whole form: head, settings of the meter, readings, days, signatures, the box of point 61. Each column is explained at a touch: "Нажмите на столбец, чтобы узнать, что в нём.", and where the form is wider than the window "Форму можно двигать вбок." The slips of the pen that the printed form keeps are corrected here, because a visitor would take them for ours | [What stands in each cell](../modules/journals/form.md#what-stands-in-each-cell) |
| Столбцы | what each is, its unit, and its name in the archive of the Эльф-03, or "Считается", or for НС "Нет в архиве"; which totals are means; the ones that usually stay empty, by name only until a supplier says what they are | [glossary](../../discovery/glossary.md) |
| Показания на начало и конец | opening plus the days is closing, and the next month begins there | I-04 |
| Где чаще всего ошибаются | the five mistakes, each with a clip of the form, at most two sentences and a link: copied days, empty rows in means, hours lost shown as 0, m³ as tonnes, rounded readings. "Чаще всего" is not claimed: it says "Что стоит проверить" | E-01, E-03, E-05, E-06, E-08 |

### `/spravka/`

Each article: the answer in its first paragraph, then an example in figures, then how one does it by hand, then one sentence on what the platform does.

| Article | First paragraph | Then | From |
| --- | --- | --- | --- |
| Нет показаний за последние дни | Если архив сняли до конца периода, за последние дни показаний нет. Их можно рассчитать, но в журнале должно быть видно, что это расчёт. Когда показания появятся, разницу нужно исправить. | why it happens; the example; what happens if one just copies the rows | [A day without readings](../modules/periods/calculation.md#a-day-without-readings), E-01, E-02. That the estimate repeats the last days is our rule until a supplier confirms it (D-16), and the article says so |
| Пункт 61 | Корректировка добавляет тепло за часы, когда прибор не работал, а тепло шло. Если тепло было отключено, добавлять нечего. | the formula of the form; the example with both causes; the limit of 15 days | [Lost hours and their cause](../modules/periods/calculation.md#lost-hours-and-their-cause), D-18. Which hours count as which is our reading until a supplier confirms it (Q-05), and the article says so |
| Кубометры и тонны | Теплосчётчик измеряет объём, а в форме стоит масса. Кубометр горячей воды весит меньше тонны: при 76 °C около 974 кг. | the density table; the example for one day; how to go on after an old journal with m³ | [Mass](../modules/periods/calculation.md#mass), D-19. The figure in the first paragraph comes from `expected/density.json` |
| Средняя температура | Среднюю температуру считают по-разному. Мы берём простую среднюю за дни, в которые прибор работал и есть показания. Пустая строка, посчитанная как ноль, занижает среднюю при любом способе. | the example with and without empty rows; how to write the formula in Excel (`СРЗНАЧЕСЛИ`) | [Totals, means and the carry-over](../modules/periods/calculation.md#totals-means-and-the-carry-over), D-34, E-03. The article says that this is our rule until a supplier confirms it, that point 20 of the methodology weights by mass, and that one should ask the supplier which mean they expect (Q-21) |
| Замена или сброс прибора | Запишите последний полный день старого прибора и показания нового на начало. Дни между ними не считаются. | the example; two journals in one month; the tonnes begin at 0 | [A meter that is replaced or reset](../modules/periods/closing.md#a-meter-that-is-replaced-or-reset), D-35 |

The first article has the parts "Почему их нет", "Как рассчитать", "Если просто скопировать строки", "Что делает платформа"; the others are divided in the same way. At the end of every article "Читайте также" with three links, and before it: "Это объяснение, а не юридическая консультация. Порядок расчёта согласуйте с поставщиком тепла."

### Legal texts

"Публичная оферта", "Политика обработки персональных данных", "Согласие на обработку персональных данных". Below the headline "Редакция от {date}", before it "Черновик" as long as the lawyer's text is missing; then "Содержание", the numbered text, and "Прежние редакции" with a link to each. Without an earlier one that part is missing.

### `/kontakty/` and 404

| Part | Text |
| --- | --- |
| headline | Контакты |
| seller | {seller}, ИНН {inn}, ОГРН {ogrn}, {address} |
| support | Почта {support_email}, телефон {phone}. Отвечаем в рабочие дни. |
| 404, headline; sentence | Страница не найдена; Возможно, адрес изменился. Начните с главной или со справки. |
