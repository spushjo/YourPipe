# What keepers do at the end of a month, and what else they could use

Research of 30 December 2026, for whoever writes the specification and builds from it. It changes no decision: what it says against one is marked **For the owner**.

A "remote reading service" (диспетчеризация) fetches the archives of meters through modems. A "service company" (обслуживающая организация) looks after metering units for others and often hands in their journals. Prices are per metering unit and month unless stated, read on 30 December 2026. Most price pages carry no date.

## What changes for our product

1. **Our rival is less Excel than somebody who takes the whole job.** In the first customer's own city, one company fetches the readings, makes the report and gives it to the supplier. We cover only the part between the meter's file and the paper.
2. **The price has little room.** Systems that also fetch the readings cost 213 to 400 ₽. The four minutes we save are worth about 44 ₽ of wages. We need a reason to pay other than time.
3. **Repeating days isn't better than every mean.** The trade's usual way, the mean of the last three full days, is as accurate on our sample. So D-16 should follow the supplier's habit, not our test.
4. **The trade settles an estimate inside the next report.** D-25 sends a corrected journal instead, nearly every month. We found nobody else who does that.
5. **"Export again" may mean another walk to a basement.** Whether our first advice for missing days is any use depends on how the archive is fetched, and we don't know that.
6. **Fifty buildings hardly have one model of meter.** With the Эльф-03 alone, a keeper does part of the month with us and the rest in Excel.

Points 2, 3 and 4 concern price and reported numbers, so the owner decides them. The [five questions for a real keeper](#five-questions-for-a-real-keeper) are ready to use.

## What they could use instead

**What the alternatives cost, and what one gets.**
Source: the sellers' own pages, linked in the table.

| Who | Price | Fetches readings | Makes the report | Hands it in |
| --- | --- | --- | --- | --- |
| КАРАТ-Экспресс, by the maker of the Эльф | offered for download; no price found | at the device or by modem | yes, printed or Excel | no |
| [ЛЭРС УЧЁТ](https://www.lers.ru/soft/price/), Khabarovsk, own server | 1 750 ₽ once per building for 50 to 99; updates and support 15 % of that a year after the first | modem, typed or [imported](https://docs.lers.ru/manual/conceptual/data/storage.html) | yes | not checked |
| [ЛЭРС Cloud](https://www.lers.ru/soft/lers-cloud/) | 300 ₽ per building, at least 1 200 ₽ in all | the same | yes | not checked |
| [Элдис](https://sk.eldis24.ru/) | at most 213.50 ₽ per meter, only for meters read in that month | modem or handheld reader | yes, the supplier's form made on request at no charge | by email |
| [РЭМ](https://rem-prim.ru/cost), Vladivostok | about 400 ₽ for monitoring, about 3 000 ₽ with maintenance | modem | yes | yes; whether for 400 ₽ is not said |
| Service companies in [Yekaterinburg](https://avangard-energy.ru/uslugi/servisnoe-obsluzhivanie/servisnoe-obslugivanie-uzlov-ucheta.html) and [Kamchatka](http://energo-kontrol-kamchatka.ru/obsluzhivaniye-uute-1) | 500 ₽ without VAT; 1 500 ₽, or 3 500 ₽ with maintenance | yes | yes | yes |

What it says: most of these need a modem, which costs extra; we found no current price for one. In Khabarovsk, ЛЭРС's own company asks [1 500 to 5 500 ₽](https://www.lers.ru/services/tekhnicheskoe-obsluzhivanie/) for maintenance. Two price lists show what the paper alone is worth to a buyer. КАРАТ takes [from 2 400 ₽ without and from 3 000 ₽ with](https://www.karat-npo.com/services/price/) handing in the report. A company in Omsk takes [500 ₽ for a printout and 1 200 ₽](http://www.veles-omsk.ru/index.php/service/servisnyj-tsentr/obsluzhivanie-uzlov-ucheta-teplovoj-energii-i-sistem-avtomaticheskogo-regulirovaniya) for a printout, prepared and handed in.
For us: for 50 buildings, ЛЭРС costs 87 500 ₽ once and Элдис at most 10 675 ₽ a month. Our made-up test price of 500 ₽ per building and month would be above both, for less.
Do: **For the owner:** set the price (D-28) below these systems, or say what we give that they don't.
Confidence: high for the pages, low that buyers really pay list prices.

**In Vladivostok somebody already does this job.**
Source: РЭМ, [its system](https://rem-prim.ru/rem-inform-description), [home page](https://rem-prim.ru/) and [public demo](https://inform.rem-prim.ru/demo/); [VL.ru, 28.02.2025](https://www.newsvl.ru/vlad/2025/02/28/230115/).
What it says: РЭМ reads meters by modem and passes the data on "in the form needed" to the heat supplier. It claims more than 2 500 connected sites. The whole city had 1 784 apartment buildings with a heat meter, 58 % of all. The meters in the demo are ВКТ-7, ТВ7 and ПРЭМ; there is no Эльф.
For us: many buildings in reach may be taken. Whoever still works in Excel has no modem, a model nobody reads, or a reason we don't know.
Do: ask the first customer why they don't use such a service, before anything is built. **For the owner:** whether we sell to managing companies only, or also to service companies, which make journals for many buildings at once. D-01 already allows it.
Confidence: high that the service exists; its size is its own claim, and the sites aren't all in the city.

**A report from Primorye looks like ours, with three things more.**
Source: [a daily report in РЭМ's demo](https://inform.rem-prim.ru/demo/demo10/reports?period=day&date1=23.11.26&date2=22.12.26&system=1&ns=none&output=print), a house in Dalnerechensk.
What it says: the period is 23 November to 22 December. Cubic metres and tonnes stand side by side, then the difference between the pipes in per cent and the pressures. Below are the running totals at both ends, and two signatures. The mean temperatures, 66.34 and 55.59 °C, are plain means: weighted by mass they would be 66.29 and 55.56.
For us: it supports printing both units (D-19) and the plain mean (D-34). It is the nearest thing to a local form that we have found.
Do: show it to the first customer and ask what their supplier would say to it.
Confidence: high for what it shows; that a supplier accepts exactly this is likely, not proven.

**The maker's own program already prints a report for the Эльф.**
Source: НПО КАРАТ, [КАРАТ-Экспресс 4](https://www.karat-npo.com/support/programs/karat-ekspress-4-/).
What it says: it reads the archive, keeps it in a database, prints "отчетные ведомости" and exports to Excel. It names Windows XP to 7 as its systems.
For us: the keeper has, or could have, a program that makes a report, and still pastes into Excel. Either the supplier wants another form or the program doesn't fill the last days. That reason is our product.
Do: ask to see the program. We guess that it wrote our sample file; nothing proves it.
Confidence: high for the page.

**Where we would be ahead.**
Source: the pages and manuals above, as far as they are public.
What it says: none of them shows an estimate marked on the paper, a number that leads back to its file or person, or a corrected version kept beside the one sent. ЛЭРС marks calculated, typed and incomplete values [on the screen](https://docs.lers.ru/manual/client/data/data-table.html). Элдис and РЭМ need a modem or a reader. ЛЭРС can live on typed or imported data, but it is built and priced as a system for remote reading, with a server or a rented one. We need only the file.
For us: this is the reason to pay that isn't time: no hardware, and a paper one can defend.
Do: say these two things first on the public page. Take over the marks on the screen, a sign on the day with an explanation on hover.
Confidence: medium. We saw no signed-in page, and absence from a manual isn't proof.

**What they have and we don't: the date of verification.**
Source: [ЛЭРС's price list](https://www.lers.ru/soft/price/), point 11; [Элдис](https://sk.eldis24.ru/).
What it says: ЛЭРС takes the results of verifications from the state register «Аршин». Элдис warns before the date.
For us: the [first research](metering-rules.md#a-meter-that-failed-or-whose-verification-expired) asked for this because of the law. It is also what every buyer who compares will expect.
Do: put it into the first version.
Confidence: high.

## The last days of the month

**Estimating the end of a period is normal in this trade, with the mean of the last days.**
Source: ЛЭРС УЧЁТ, [manual on daily means](https://docs.lers.ru/manual/reporting/templates/system-report-examples/measurepoint-parameters-sheet/calc-average-values.html); Элдис, [frequent questions](https://eldis24.ru/expertise/faq/).
What it says: days missing at the end of the period are told apart from gaps inside it. The estimate is the heat of the last full days divided by their hours, times 24. It goes back until enough hours are collected, in the example 68, which is three days. ЛЭРС advises making the report no earlier than the 20th. Элдис has made suppliers' forms with a top-up by the mean, with outdoor temperature, and with recalculation for abnormal situations.
For us: D-02 is common practice, although [no rule provides for it](metering-rules.md#reading-window-deadline-and-missing-days). But the method differs from D-16, and our reason for repeating days doesn't hold against this one. We had compared it only with the mean of the whole period. The same test with the ЛЭРС method:

| Hidden days at the end | Repeat the last days (D-16) | Mean of the last three full days | Mean of the period |
| --- | --- | --- | --- |
| 1 | 8.6 % | 9.1 % | 15.7 % |
| 2 | 9.5 % | 9.6 % | 14.3 % |
| 3 | 8.6 % | 8.3 % | 13.0 % |
| 4 | 6.9 % | 7.3 % | 12.7 % |

For 22 and 23 October 2026 the meter says 5.59 Gcal. Repeating gives 5.69, the three days give 5.51.
Do: make the method a setting of the supplier's form. **For the owner:** which one is the default. We suggest the mean of the last three full days, because suppliers know it and it is as good.
Confidence: high for the manual and the figures; one building only.

**The trade settles the difference inside the next report.**
Source: the same page of the ЛЭРС manual; the forum threads on "досчёт" in the [first research](metering-rules.md#reading-window-deadline-and-missing-days).
What it says: a printed line adds "(1) + (2) − (3)": measured, plus this month's top-up, minus last month's.
For us: D-25 prepares a corrected October journal, has it signed, and only then lets November close. By the usual way, November would carry one more line: October's estimate 5.69, measured 5.59, difference −0.10 Gcal. No second signature, no paper for a month already billed. Against it: October's journal stays wrong on its own, and each form needs a place for the line.
Do: ask the supplier which one they take. **For the owner:** whether a line in the next journal becomes the normal way, and the corrected journal the exception.
Confidence: high that the formula exists. The manual's example doesn't show where the real readings of the topped-up days enter, so don't copy it; work out our own.

**The archive may end early because fetching takes days.**
Source: somebody from a managing company in Asbest, [RosTeplo, 2014](https://www.rosteplo.ru/forum/4/6816/); Элдис, [article on remote reading](https://eldis24.ru/news/articles/dispetcherizatsiya-uzlov-ucheta-teplovoy-energii/).
What it says: in Asbest they read all meters around the 15th, need three to four days for reading and working through, and hand in paper. Otherwise the town wouldn't be finished before the bills. Without a modem somebody goes to each meter with a laptop or a handheld reader.
For us: this may explain our sample, where the archive always ends between the 19th and the 22nd. The first research says "ask for a new export first". For a keeper with a modem that is a click. For one without, it is another trip to every building, and they will choose the estimate.
Do: store for each meter how its archive is fetched, and offer the new export first only where that is easy. Show the keeper on the 23rd which files end too early, all at once, so that one round is enough.
Confidence: high that such rounds exist, low that our keeper makes one. Question 1 below settles it.

## Moving in from Excel

Added on 31 December 2026 for the area `first-day`.

**A report has to open with the totals the last one closed with.**
Source: [Минсккоммунтеплосеть](https://mkts.by/index.php/news/764-priem-pokazanij-priborov-ucheta-za-yanvar-2026-goda), a supplier in Belarus, January 2026; [our keeper](../discovery/evidence.md#what-a-keeper-told-us); the sample's sheets.
What it says: in Minsk "начальные показания текущего отчетного периода должны совпадать с конечными показаниями предыдущего отчетного периода". Our keeper has journals returned for running totals. In the sample's sheets the closing hours are shown without decimals and held with two: S10 of `10.26` shows 3170 and holds 3170.46.
For us: whoever moves in types the closing readings of the last paper, also if the display of the meter says something else.
Do: name the cell, take what is typed, and print where it was read.
Confidence: medium. The rule is another country's; that ours looks at totals we have from one keeper.

**Others let a list of buildings come from Excel.**
Source: ЛЭРС УЧЁТ, [manual](https://docs.lers.ru/manual/web/service/web-excel-import.html); [its forum](https://forum.lers.ru/t/dorabotka-importa-iz-excel/139), September 2026.
What it says: objects, premises and metering points are imported from an `.xlsx`, whose template the program writes itself. In the forum somebody says that entering one residential building with all its flats takes "целый рабочий день", most of it typing and waiting.
For us: we have about seven fields for each building and no flats. For 50 buildings that is still an afternoon, and the four readings have to be looked up in 50 Excel files either way.
Do: take number and model from the meters' files and the rest from the building before. **For the owner:** whether a table of buildings is worth building, once somebody has moved in with 50.
Confidence: high that others have it; nobody has timed ours.

## What goes wrong, in their words

**Why reports come back.**
Source: a supplier's employee on [RosTeplo, 2017](https://www.rosteplo.ru/forum/4/6602/p460); [Линкор](https://xn----otbhblio.xn--p1ai/uzly-ucheta-i-metrologiya/sdacha-otchetov-v-moek), a Moscow company that sells handing in; a [resident quoting their managing company, 2017](https://www.rosteplo.ru/forum/4/7741/).
What it says:

- The supplier's sales office refused a report because heat didn't equal supply minus return. The maker blamed rounding.
- Линкор names too large a difference between the pipes, above 2 %; an expired verification of a single pressure sensor; an electronic file in an outdated format; and coming late. It takes the 2 % from decree 1034, which we didn't check.
- The resident heard that the supplier only looks whether the difference between the pipes is 0.4 to 0.5 %.

For us: people check sums and the balance of the pipes first. Our sums hold, because mass is rounded for each day ([Units](../spec/numbers.md#units-and-rounding)). We don't check the balance. On the sample it would never cry wolf: by mass it stays within 1.4 % on all 306 days with flow, and within 0.8 % on the 34 of the export.
Do: add a note when a day's or a period's mass differs by more than 2 % between the pipes, and show the per cent on the page. A day above it asks for a look and doesn't stop closing. When a journal is marked as returned, offer these reasons to choose from; that also answers Q-08 over time.
Confidence: medium. Three voices, two of them from Moscow or unknown places, and Линкор sells the remedy.

### How suppliers take the reports

Added on 31 December 2026 for the area `many-buildings`.

Source: suppliers' own pages: [Vologda](https://vgts35.ru/potrebitelyam/pokazaniya-priborov-ucheta), [Komi](https://komiesc.ru/business/clients/teplosnabzhenie/kak-peredat-pokazaniya-yur-litsult/).
What it says: Vologda takes building meters from the 23rd to the 26th "включая праздничные и выходные дни", by email or on paper. Komi wants the signed originals by the 25th, and by email the daily readings as `.xls` or `.txt` with a certified copy as PDF. Each message has to name the contract, the address, the company and the serial number; if data are lacking, the readings "не могут быть приняты в обработку". A correction is the whole message once more, marked "корректировка данных". Neither page speaks of several buildings at once.
For us: a date on a Sunday stays a date on a Sunday, so a reminder has to come before the weekend. Excel and PDF both have a taker. An empty contract number may cost the whole report at such a supplier, while we only warn (D-20). A corrected report is a known thing there, which speaks to Q-08.
Do: remind on the Friday before. Put a missing contract number where people see it before they close. Ask our supplier whether a list of the journals comes with them.
Confidence: high for the two pages; neither is our supplier.

**Every make has its own program and its own file.**
Source: Asbest and Элдис's article, as above.
What it says: the town has meters of several makers, each with its own, mostly free program and file format. Handing in electronically failed on the question "in which format?". Элдис says the same of handheld readers: most come from the maker of a meter and fit few models.
For us: this is the strongest reason to leave Excel and the strongest not to come to us. One place for all makes is worth something; one place for the Эльф-03 is one more program. D-21 adds a model only when a customer sends a file, so everybody's first month begins with waiting.
Do: ask the first customers for the list of their models and one export of each before the start, and ship those profiles. Until a model can be read, let the keeper bring its days in by pasting a table, so that the whole month is in one place.
Confidence: high that makes are mixed in general, unknown for our customers.

**People pay for work taken off them, not for a program.**
Source: [Burmistr.ru, 2019](https://burmistr.ru/forum/?FID=27&PAGE_NAME=read&TID=9882&TITLE_SEO=9882-ustanovka-sistemy-eldis-na-pribory-ucheta-po-teplu&t=754), managers of buildings on Элдис.
What it says: one pays 3 500 ₽ for monitoring, adjustment, verification and handing in, and calls that worth it; programs on subscription are "фуфло", needed only by those who sell them. One uses Элдис in the third year and likes it, but it doesn't tell them when a meter has stopped, so they watch themselves.
For us: a subscription for a program meets distrust. What counts is what no longer has to be watched.
Do: judge the first version by what the keeper no longer does: remember dates, look for the empty day, compare with last month. Tell them unasked when a file shows a meter that stood still.
Confidence: low to medium; few voices, seven years old. Элдис advertises such warnings today.

## Why leave Excel for us, and why not

| For | Against |
| --- | --- |
| Errors nobody sees: 12 of 13 sheets have wrong means, 10 have unmarked copies ([evidence](../discovery/evidence.md#what-is-wrong-in-the-journal)) | Nobody has complained. The supplier has accepted these sheets, as far as we know |
| A forgotten date or an expired verification can cost the month's measured heat, billed by norm instead | Only true once we have the dates; today's specification has no verification |
| One place for many buildings and makes | Only with their makes |
| A number can be explained to a resident or a court | Matters on the day of a dispute, not each month |
| No hardware and no server | Whoever has a modem already gets reports with it |
| The next month starts by itself, without typing opening readings | Four minutes a building is bearable, and Excel is free and theirs |

**The time saved doesn't pay for us.**
Source: the owner's estimate of 4 to 10 minutes a journal; the mean wage in Primorye, 108 800 ₽ in June 2026, as [reported by a regional site](https://kprim.ru/soczialno-ekonomicheskoe-polozhenie-primorya-v-yanvare-iyule/); our own sum with 164.4 hours a month.
What it says: 44 to 110 ₽ of wages a journal, before the employer's contributions. For 50 buildings at 4 minutes that is 3 hours and 20 minutes a month.
For us: our main measure of success is working time ([Capabilities](../spec/product/capabilities.md#measures-of-success)). It says whether they stay, but not why they would pay. Nobody has timed the parts outside the four minutes: fetching the archive, signing, delivering, answering questions.
Do: have the whole way timed once. Measure also what the keeper was saved from: days found, dates kept, returns avoided.
Confidence: high for the sum, low for the four minutes, which nobody has measured.

**Paying only for the months in use is normal here.**
Source: Элдис, [frequent questions](https://eldis24.ru/expertise/faq/) and [conditions](https://eldis24.ru/products_and_services/iis-eldis/).
What it says: one pays afterwards, and only for meters read at least once in the month. In summer one may simply stop. The trial is 21 days or a month.
For us: we take money in advance, for a fixed number, by month or year (D-23, D-28). Our trial of 30 days for one building is in line. But 30 days hold a single end of a period, and the proof of our worth, the settled estimate, comes a month later.
Do: **For the owner:** let the trial last until the second journal is made, or keep 30 days. Leave paying in advance as it is, and expect the question.
Confidence: high for Элдис.

## Five questions for a real keeper

After the GOV.UK guidance on [watching people at work](https://www.gov.uk/service-manual/user-research/contextual-research-and-observation) and on [interviews](https://www.gov.uk/service-manual/user-research/using-in-depth-interviews): watch the real work with their own files, stay quiet while they work, ask open questions about real cases, and don't talk about how things "should" be. Plan one to three hours. Don't show our product before the end, or they will talk about it instead of their work.

**When:** between the 22nd and the 26th of a month, while a journal is really being made. **Note:** the clock at every change of program, everything typed by hand, everything looked up elsewhere, every sigh.

**To begin:**
> Здравствуйте! Мы делаем программу для журналов учёта тепла и хотим понять, как вы работаете сейчас. Проверяем не вас, а свои догадки. Сделайте, пожалуйста, один журнал так, как делаете обычно, а я посижу рядом и иногда спрошу. Можно я буду записывать и фотографировать экран? Можно отказаться или остановиться в любой момент.

1. **В начале, пока открывают файл:** «Откуда у вас этот файл? Расскажите, как его сняли с прибора в этот раз: кто, когда, чем, и сколько это заняло по всем домам».
   - Дальше: «А если снять его ещё раз 24-го, что для этого нужно сделать?»
   - *Decides: whether "export again" is a real first answer, and which part of the work we don't cover.*
2. **Когда дойдут до последних дней периода:** «Что вы сейчас делаете с этими днями и почему именно так?»
   - Дальше: «Кто так решил? Знает ли об этом теплоснабжающая организация? Что бывает потом, когда появляются настоящие показания?»
   - *Decides: D-16 and D-25, the way to estimate and to settle.*
3. **Перед печатью:** «Как вы понимаете, что журнал можно отдавать? Покажите, на что вы смотрите».
   - Дальше: «Когда вы в последний раз заметили ошибку? Как это было?»
   - *Decides: which checks we need, and whether anybody compares with the month before.*
4. **После подписи:** «Расскажите про последний раз, когда журнал вернули или из-за него позвонили. Что было не так и что вы сделали?»
   - Дальше: «Можно посмотреть тот журнал? А чем закончился месяц?»
   - *Decides: Q-07 and Q-08, and whether the fear we build on exists.*
5. **В конце:** «Покажите список всех ваших домов и приборов. Для каких всё делается так же, а для каких иначе?»
   - Дальше: «Что вы уже пробовали вместо Excel: программу прибора, обслуживающую компанию? Почему остались на Excel?»
   - *Decides: which models come first, and whether there is a reason to pay.*

**Don't ask** «Вам понравилась бы такая программа?» or «Сколько бы вы заплатили?»: people answer politely. Ask what they pay today and to whom.

**Take along, if allowed:** the finished journal, the file it came from, one returned journal, an export of every other model, and photos of the screen.

## Assumed so far without a source

- The keeper's alternative is Excel. It is also the maker's program, a service company or a remote reading service.
- Making the journal is the work. Fetching the archive may be more of it.
- People leave because of time ("if that fails, people go back to Excel"). At four minutes a journal, time alone is a weak reason.
- Our own test shows that repeating is the better estimate. It shows that only against the mean of the whole period.
- A corrected journal is what a supplier expects. The only practice we found is a line in the next report.
- The keeper works for the managing company. They may as well work for a service company.

## Looked for and not found

- Anybody describing the last evening of the month in their own words, or timing a journal. Forums are about faults and law, and most threads are from 2014 to 2019.
- A program that takes a file from any make and prints the supplier's form, without modem or reader. Two searches found none; ЛЭРС's import comes nearest. That is a gap or a sign that nobody pays for it.
- Independent reviews of ЛЭРС or Элдис. Testimonials on their own sites are left out. ЛЭРС's forum threads found by search had moved and couldn't be read.
- How many journals are returned.
- What the "8 000 modern meters" are that Vladivostok is said to have [installed before October 2025](https://vladivostoktimes.ru/news/47571), and who reads them. If the supplier reads buildings itself, the journal could disappear there.
- МОЭК's page on errors in submitted readings refused us (online-moek.ru).
- Whether a supplier wants a list of the journals handed in together. Two searches on 31 December 2026 found none.
- Whether one reminder shortly before a date works better than an earlier one. For taxes a [trial in Indonesia](https://www.socialscienceregistry.org/trials/10387) compares 13 days with 2; we read only a summary of its registration and found no result.

## Questions only people can answer

**The owner**
1. Is the price below that of systems that also fetch the readings, or what do we give that they don't (D-28)?
2. Do we also sell to service companies?
3. Which estimate is the default, and does the difference go into the next journal or into a corrected one (D-16, D-25)?
4. Does the trial last 30 days or until the second journal (D-26)?
5. Will you watch one keeper between the 22nd and the 26th of January 2027?

**The first customer**
1. How many buildings, which models of meters, and which of them have a modem?
2. Who looks after the metering units, and what do they cost a month?
3. Why Excel, although the meter's program prints a report?

**The supplier**, in writing, with the four questions of the [first research](metering-rules.md#questions-only-people-can-answer)
1. Does any managing company hand in reports from РЭМ-Информ, ЛЭРС or Элдис, and could we see an accepted one?
2. Do you plan to read the building meters yourselves?
