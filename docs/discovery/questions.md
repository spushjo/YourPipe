# Questions

For `/discover`, in the order of what a wrong guess would cost. Each says what the real files show (`evidence.md`), so that the person answering talks about their own journal and not about a theory. An answer becomes a row in `decisions.md` and leaves this list. A question whose decision is `default` stays: the project works with the owner's choice until the supplier or the customer answers.

## Numbers people pay by

- **Q-01 (D-16). Which estimate does the supplier accept for a day without readings, and for how many days?** We offer a new export first, then an earlier end, then the mean of the last three full days, marked, for up to 15 days. For 22 and 23 October 2026 that gives 5.50 Gcal, the meter later said 5.59. [No rule we found](../research/metering-rules.md#reading-window-deadline-and-missing-days) allows estimating days on which the meter worked. Get the answer in writing from one supplier.
- **Q-24 (D-41). Does the supplier accept the difference as a line in the next journal?** November 2026 would show 93.04 Gcal and +0.09 for October. The keeper wants it that way, and [the trade does it](../research/people-and-alternatives.md#the-last-days-of-the-month). If the supplier insists on a corrected October, D-25 applies to estimates again.
- **Q-25 (D-42). What does the supplier bill while a meter is out of order?** Housing law says [the mean of 12 months](../research/metering-rules.md#a-meter-that-failed-or-whose-verification-expired) for the days without the meter. We use the formula of point 61 until their figure is there. For ten days of October 2026 that is 27.95 Gcal, and the working meter measured 25.73.
- **Q-05 (D-18). When does the supplier correct lost hours?** The keeper thinks that the heat was off from 26 May to 1 June 2026, so nothing is added; otherwise it would be 8.82 Gcal. Does the supplier accept a person's word for days above one hour, or only a signed act? Which status codes count?
- **Q-36 (D-16). More than 15 unread days: does the supplier's figure replace the whole period or only those days?** For a failed meter the owner chose only the days (D-42). For days that merely weren't read the old rule still stands, and two rules for nearly the same case are hard to explain. We recommend only the days for both. For the owner.
- **Q-06 (D-19). Does the supplier use the tonnes columns for anything?** In the sample they held cubic metres, 2.9 % more than the mass. We will print the mass. Would the change make them ask questions, and do they accept that the tonnes start again at 0 while the old total goes on in the boxes for volume?
- **Q-20 (D-33). Does the closing reading include the correction for lost hours?** For June 2026 that would be 8.82 Gcal. We keep it out, so that the reading stays comparable with the meter, and count it in the period's total.
- **Q-21 (D-34). How does the supplier want the mean temperatures?** We print the plain mean of the days on which water flowed. Point 20 of the methodology weights by mass. For November 2026 the mean return temperature is about 58 °C plain and about 61.5 °C weighted.
- **Q-03 (D-17). Which day does the contract name as the end of a period?** The keeper follows "a set schedule" of the supplier, and housing law has the meter read from the 23rd to the 25th. Three buildings end on the 22nd or 23rd.
- **Q-38. What happened in the building with the ТВ-7?** Its September 2026 journal holds nine days of October's (E-11), and from December 2025 on it names another device, while the totals go on (E-13). Was the device replaced, and what did the supplier bill for September?

## The journal itself

- **Q-08 (D-20, D-25). What makes a supplier return a journal, and how do they take a corrected one for a month already billed?** The keeper names small things: a wrong date, running totals that don't fit. How often it happens is unknown. Ask for one accepted, one returned and one corrected journal.

## What comes in

- **Q-39 (D-21, D-45, D-47). What do the 100 buildings have?** Which meter models, how many are read by hand, which are open systems or have a second input for hot water. The keeper says that it depends on when a house was built. It decides which profiles and test files come first.
- **Q-16 (D-11). Which service fetches the readings today, what does it cost, and does it let a program download the files?** Most of the buildings are connected by Ethernet and their files, daily or hourly, are downloaded from its website.
- **Q-15. Which water does the second input of the Эльф-03 count?** `Vc` is the volume of a [separate water meter](../research/readings-quality.md#files-of-other-meters), with its own hours and status. It shows 0 to 0.1 m³ a day.

## Customers and money

- **Q-37 (D-28). What are the other prices?** 150 ₽ per building and month is set. Still open: a year per building, and a month and a year per meter. We suggest ten months' price for a year. For the owner, before launch.
- **Q-40 (D-29). Two edges of moving a building.** May it move in the middle of a period, and who corrects a journal that the old organisation sent, if the supplier returns it after the move? We suggest: only at the end of a period, which a person may move or split (D-17), and the new organisation corrects, because the old one only reads. For the owner, before `access` is written.
- **Q-12. May the supplier's inspector have a login?** D-22 names three roles and none for the supplier. Until someone answers: no login of their own.

## Files that would settle more than any answer

An export of the ТВ-7 as it comes from the website of the service, daily and hourly; exports of every other model; a journal the supplier accepted and one it returned; the supplier's own requirements; the contract's section on metering; the last verification and the act of admission of one unit; an example of a corrected bill.

The two journals of [the second visit](evidence.md#two-more-buildings) are not in the repository yet. The owner removes the name, the telephone and the contract number and copies them to `docs/discovery/sources/`.

## Messages ready to send

**To the heat supplier.** It names no building and doesn't say that days were filled in before.

> Здравствуйте! Мы готовим программу, в которой управляющие компании ведут журналы учёта тепла, и хотим, чтобы журналы подходили вам. Ответьте, пожалуйста, письменно на несколько вопросов.
>
> 1. Прибор работал, но на день сдачи нет показаний за последние один–два дня периода. Примете ли вы за эти дни среднее за три последних полных дня с пометкой «расчёт»? Пример: период 6–23 октября, показания есть по 21-е, за 22-е и 23-е ставим по 2,75 Гкал, всего 48,00 Гкал. Сколько таких дней допустимо?
> 2. Потом приходят настоящие показания: за эти два дня 5,59 Гкал вместо 5,50. Можно ли показать разницу отдельной строкой в журнале за ноябрь («октябрь: +0,09 Гкал»), или нужен исправленный журнал за октябрь?
> 3. Когда вы делаете корректировку за часы нештатной работы: с какого количества часов, по каким кодам прибора и нужен ли двусторонний акт? Входит ли корректировка в показания на конец периода?
> 4. Прибор вышел из строя на десять дней. Как вы считаете тепло за эти дни? А если показаний нет больше 15 дней: заменяете весь период или только эти дни?
> 5. В графах «т» мы печатаем массу, а не кубометры, и начинаем её с нуля, а прежний итог продолжаем в м³. Удобно ли вам это? Среднюю температуру считать простой или взвешенной по массе?
> 6. До какого числа, в какой форме и как сдавать журнал: на бумаге, файлом по почте? Почему вы чаще всего возвращаете журналы?

**To the keeper.**

> Здравствуйте! Спасибо, ваши ответы очень помогли. Осталось несколько вопросов.
>
> 1. Пришлите, пожалуйста, список домов: модель прибора, как снимаются показания (удалённо или вручную), есть ли отдельный учёт горячей воды и берут ли её прямо из отопления. Адреса не нужны, хватит номеров.
> 2. Скачайте с сайта по одному файлу для каждой модели, как есть: посуточный и почасовой архив.
> 3. Как называется компания, которая собирает показания удалённо, и сколько она берёт за прибор в месяц? Можно ли получать от неё файлы автоматически?
> 4. В журнале за сентябрь 2026 по дому с ТВ-7 первые девять строк — это 27 сентября – 5 октября, они же стоят и в октябрьском журнале (13,25 Гкал). Поставщик это заметил? Как посчитали сентябрь?
> 5. В том же доме с декабря 2025 указан другой номер прибора. Его меняли?
> 6. Какой день конца периода указан в договоре? Можно посмотреть раздел об учёте?
> 7. Что подключено ко второму входу Эльф-03, который считает воду?

## Wishes

Ideas about screens and technology that come up on the way, one line each.

- Fetching the readings with our own modems instead of a paid third party (keeper, 30 December 2026; D-11).
