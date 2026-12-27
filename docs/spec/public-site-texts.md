# Public site: texts

Summary: the Russian texts of the public pages: title and description of each for search engines, every sentence of the first page and of the prices, and for the other pages their headings with what each part has to say and where it comes from.
Read this when: you write or change a public page, or check whether a claim on one may be made.

What the pages are for and how they look is in [public-site.md](public-site.md). They speak [as the interface does](screens-texts.md#how-it-speaks): "вы", short sentences, no exclamation marks. Wording is my own choice and the owner's to change; a claim about the product or the law is not wording and needs its source. `{product}` is the name of the product, `{…}` other values that come from the server or from `expected/site.json`.

## Title and description

| Page | `title` | `description` |
| --- | --- | --- |
| `/` | Журнал учёта тепла из архива теплосчётчика — {product} | Загрузите архив теплосчётчика и получите журнал учёта тепловой энергии в PDF и Excel. Видно, откуда каждое число. 30 дней бесплатно. |
| `/vozmozhnosti/` | Возможности: от архива прибора до журнала — {product} | Как проходит месяц: загрузка архивов, проверка показаний, расчёт пропущенных дней, закрытие периода, журнал и исправления после отправки. |
| `/ceny/` | Цены за дом или прибор — {product} | Подписка по числу домов или приборов, на месяц или на год. Первый дом 30 дней бесплатно, без карты. Оплата картой или по счёту. |
| `/pribory/` | Какие теплосчётчики поддерживаются — {product} | Модели приборов, архивы которых читаются, форматы CSV, XLS и XLSX, и как подключить новую модель. |
| `/pribory/elf-03/` | Эльф-03: архив и журнал учёта тепла — {product} | Что есть в посуточном архиве теплосчётчика Эльф-03, что означают его столбцы и коды и как сделать из него журнал учёта. |
| `/zhurnal-ucheta-tepla/` | Журнал учёта тепловой энергии: как заполнить | Разбираем форму по столбцам: Тш, Тн, V1, М1, t1, Qот. Откуда берётся каждое число и где чаще всего ошибаются. |
| `/spravka/` | Справка по учёту тепла в доме — {product} | Короткие ответы: дни без показаний, пункт 61 методики, кубометры и тонны, средняя температура, замена теплосчётчика. |
| `/spravka/net-pokazaniy/` | Нет показаний теплосчётчика за последние дни | Архив сняли раньше конца периода. Как посчитать эти дни, как отметить их в журнале и что делать, когда показания придут. |
| `/spravka/punkt-61/` | Пункт 61 методики: корректировка тепла | Когда потерянные часы добавляют тепло, а когда нет. Формула из журнала учёта и расчёт на примере. |
| `/spravka/kuby-i-tonny/` | Кубометры и тонны в журнале учёта тепла | Прибор считает объём, а в форме стоит масса. Почему это не одно и то же и как перевести м³ в тонны. |
| `/spravka/srednyaya-temperatura/` | Средняя температура за месяц в журнале | Почему пустые строки и дни простоя портят среднюю, какие дни берём мы и о чём спросить поставщика. |
| `/spravka/zamena-pribora/` | Замена или сброс теплосчётчика среди месяца | Что записать, чтобы журнал сошёлся: последний день старого прибора, показания на начало, дни без учёта. |
| `/kontakty/` | Контакты — {product} | Кто оказывает услугу, реквизиты, почта и телефон поддержки. |
| `/oferta/` | Публичная оферта — {product} | Условия, на которых оказывается услуга, оплата и возврат. |
| `/politika/` | Политика обработки персональных данных — {product} | Какие данные мы храним, зачем, где и как долго. |
| `/soglasie/` | Согласие на обработку персональных данных — {product} | Текст согласия, которое даётся при регистрации. |
| `/404.html` | Страница не найдена — {product} | |

A `title` has at most 60 characters. The name of the product has at most 15 ([setting](operations.md#settings)), so the words before it have at most 42. The titles without a name in the table stay without one.

## The first page

| Part | Text |
| --- | --- |
| 1, headline | Из архива прибора — в журнал учёта тепла |
| 1, sentence | Загрузите файл теплосчётчика. Платформа найдёт прибор, проверит показания и сделает журнал для поставщика в PDF и Excel. |
| 1, button; below it | Попробовать бесплатно; 30 дней, один дом, без карты |
| 1, link beside | Как проходит месяц |
| 1, below the sheet | Данные выдуманы |
| 2, headline | Спросите любое число |
| 2, sentence | Нажмите на ячейку журнала. Вы увидите строку файла, человека, который ввёл значение, или день, который повторён. |
| 2, one of a file, typed, estimated | Файл «{file}», строка {line}; Введено вручную, {name}: «{reason}»; Показаний нет. Повторены показания за {day} |
| 3, headline | Показания пришли после отправки |
| 3, sentence | Последние дни периода почти всегда без показаний: архив снимают раньше. Платформа рассчитает их и отметит в журнале, а когда придут настоящие, подготовит исправленный журнал. Отправленный остаётся как был. |
| 3, on both sides | Отправлен {day}; Исправленный журнал № 1 |
| 4, headline | Пять домов или триста |
| 4, sentence | Месяц начинается с того, что требует решения. Остальное можно закрывать подряд. |
| 5, headline | Цена за дом или за прибор |
| 5, sentence | Выберите, что считать, и срок: месяц или год. |
| 5, field; result; no price is set | Сколько у вас домов; {amount} ₽ в {length: месяц \| год}; Напишите нам, и мы назовём цену |
| 6, headline | Почему этому можно доверять |
| 6, first | **Данные в России.** Серверы и копии находятся в России. |
| 6, second | **Отправленное не меняется.** Исправление — это новый журнал рядом с прежним. |
| 6, third | **Всё можно забрать.** Показания, файлы и журналы скачиваются одним архивом, и после окончания подписки тоже. |
| 6, fourth | **Вы знаете, с кем имеете дело.** {seller}, ИНН {inn}. |
| 7, headline of the questions | Частые вопросы |
| 7, end | Сделайте следующий журнал здесь; Попробовать бесплатно |

The questions, which open on the page and are in the HTML in full:

| Question | Answer |
| --- | --- |
| Мой теплосчётчик подойдёт? | Сейчас читаются посуточные архивы Эльф-03 в CSV, XLS и XLSX. Другую модель мы настроим по образцу вашего файла: загрузите его, он подождёт. |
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
| in the table | {amount} ₽ за дом в месяц (and the same for the other three) |
| a price that isn't set | Напишите нам, и мы назовём цену |
| no prices came, or no script | Сейчас цены не видны. Обновите страницу или напишите нам: {support_email} |
| trial | Первые 30 дней бесплатно: один дом, без карты |
| what counts | Считаются дома или вводы, которые сейчас в работе. То, что в архиве, не считается. Замена прибора на том же вводе ничего не стоит. |
| included | В каждую подписку входит всё: любое число сотрудников до 200, загрузка архивов, журналы, исправления, полная выгрузка. |
| adding | Добавить дом можно в любой день: заплатите только за оставшиеся дни срока. |
| renewing | Подписка на карту продлевается сама: галочка стоит с самого начала. Её можно снять при оплате или позже, в любой момент до списания. За три дня мы пришлём сумму и дату. |
| paying | Картой на сайте или по счёту от организации. Чек придёт на почту. |
| refund | Оплаченный срок действует до конца, деньги за него не возвращаются, кроме случаев, которые требует закон. Подробнее в оферте. |

Sources: D-05, D-23, D-26 to D-28, D-36 to D-38 and [accounts-subscription.md](accounts-subscription.md). "Included" is C-01 to C-21.

## What the other pages say

Each row is a part of its page. The builder writes it out in the words of its source and adds no claim. Points of the methodology are quoted only as far as [evidence.md](../discovery/evidence.md) and [periods.md](periods.md) quote them; anything more has to be read in the order itself first (99/пр), and the article links to it.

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
| Другой прибор | what a file needs: one row per day with date, heat, volumes, temperatures and hours; upload it, it waits; we set it up without a new program | [ingestion.md](ingestion.md#what-a-device-profile-describes) |
| Эльф-03: что в архиве | each column that is read, with its unit and its name on the form; the columns that aren't read | [profile](ingestion.md#the-profile-of-the-эльф-03) |
| Эльф-03: коды | the four codes seen with their texts, and that their meaning is ours to confirm | [glossary](../discovery/glossary.md#status-codes-seen) |
| Эльф-03: даты | month before day in the file, and how one tells | [ingestion.md](ingestion.md#dates-in-either-order) |

How the archive is taken out of the device is not known to us. The page says it only after somebody who does it has told us; until then the part is missing.

### `/zhurnal-ucheta-tepla/`

"Журнал учёта тепловой энергии". First paragraph: Журнал — это сведения за месяц, по которым поставщик выставляет счёт за тепло дома. Одна строка — одни сутки, внизу итоги и показания на начало и конец.

| Part | Says | From |
| --- | --- | --- |
| Форма целиком | the made-up month in the form, with each column explained at a touch | [journals.md](journals.md#what-stands-in-each-cell) |
| Столбцы | what each is, its unit, where it comes from; the ones that usually stay empty | [glossary](../discovery/glossary.md) |
| Показания на начало и конец | opening plus the days is closing, and the next month begins there | I-04 |
| Где чаще всего ошибаются | the five mistakes, one sentence and a link each: copied days, empty rows in means, hours lost shown as 0, m³ as tonnes, rounded readings. "Чаще всего" is not claimed: it says "Что стоит проверить" | E-01, E-03, E-05, E-06, E-08 |

### `/spravka/`

Each article: the answer in its first paragraph, then an example in figures, then how one does it by hand, then one sentence on what the platform does.

| Article | First paragraph | Then | From |
| --- | --- | --- | --- |
| Нет показаний за последние дни | Если архив сняли до конца периода, за последние дни показаний нет. Их можно рассчитать, но в журнале должно быть видно, что это расчёт. Когда показания появятся, разницу нужно исправить. | why it happens; the example; what happens if one just copies the rows | [periods.md](periods.md#a-day-without-readings), E-01, E-02. That the estimate repeats the last days is our rule until a supplier confirms it (D-16), and the article says so |
| Пункт 61 | Корректировка добавляет тепло за часы, когда прибор не работал, а тепло шло. Если тепло было отключено, добавлять нечего. | the formula of the form; the example with both causes; the limit of 15 days | [periods.md](periods.md#lost-hours-and-their-cause), D-18. Which hours count as which is our reading until a supplier confirms it (Q-05), and the article says so |
| Кубометры и тонны | Теплосчётчик измеряет объём, а в форме стоит масса. Кубометр горячей воды весит меньше тонны: при 76 °C около 974 кг. | the density table; the example for one day; how to go on after an old journal with m³ | [periods.md](periods.md#mass), D-19. The figure in the first paragraph comes from `expected/density.json` |
| Средняя температура | Среднюю температуру считают по-разному. Мы берём простую среднюю за дни, в которые прибор работал и есть показания. Пустая строка, посчитанная как ноль, занижает среднюю при любом способе. | the example with and without empty rows; how to write the formula in Excel (`СРЗНАЧЕСЛИ`) | [periods.md](periods.md#totals-means-and-the-carry-over), D-34, E-03. The article says that this is our rule until a supplier confirms it, that point 20 of the methodology weights by mass, and that one should ask the supplier which mean they expect (Q-21) |
| Замена или сброс прибора | Запишите последний полный день старого прибора и показания нового на начало. Дни между ними не считаются. | the example; two journals in one month; the tonnes begin at 0 | [periods.md](periods.md#a-meter-that-is-replaced-or-reset), D-35 |

At the end of every article: "Это объяснение, а не юридическая консультация. Порядок расчёта согласуйте с поставщиком тепла."

### `/kontakty/` and 404

| Part | Text |
| --- | --- |
| headline | Контакты |
| seller | {seller}, ИНН {inn}, ОГРН {ogrn}, {address} |
| support | Почта {support_email}, телефон {phone}. Отвечаем в рабочие дни. |
| 404, headline; sentence | Страница не найдена; Возможно, адрес изменился. Начните с главной или со справки. |
