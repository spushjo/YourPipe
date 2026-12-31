# What the law and the suppliers demand of a heat journal

Research of 30 December 2026, for whoever writes the specification and builds from it. It changes no decision: what it says against one is marked **For the owner**.

"The decree" is government decree 1034 of 18.11.2013, "the methodology" is order 99/пр of 17.03.2014. "Rules 354" and "Rules 124" are the housing rules of decrees 354 of 06.05.2011 and 124 of 14.02.2012. A managing company is the party that hands in the journal, the supplier the one that accepts it.

## What changes for our product

1. **The missing last days are mostly a matter of when somebody exports.** Housing law has the building meter read from the 23rd to the 25th and the readings handed over by the 26th. In all ten sheets of the sample with copied days, the meter was last read for a day between the 19th and the 22nd. An export on the 24th holds every day up to the 23rd. So the product should first ask for a new export at the right time, then offer to end the period on the last day read, and estimate only as a third way. No rule we found lets anybody estimate days on which the meter worked and merely wasn't read. This speaks against D-16 as the normal path.
2. **An expired verification makes the meter count as failed**, whatever it shows. We store no date for it and warn nobody.
3. **For a failed meter our customers have a rule of their own**, and it isn't the one we built on: the mean daily heat of the past 12 months, adjusted to the weather, for up to six billing months with heating, then the norm per square metre. The 15 days in D-16 come from the rule for other consumers.
4. **Lost hours: three parts of D-18 have no source.** These are the threshold of one hour, the cause that a person picks, and counting a day with a loss as a whole day. Courts disagree on whether lost hours add heat at all. What decides is a signed act, and we don't ask for one.
5. **The report has more to show than our form.** Suppliers ask for cubic metres and tonnes side by side, pressures, hours by kind of abnormal situation and their code. Several take a file by email and want no paper.
6. **The meter forgets.** The Эльф keeps 128 days of daily values. Whatever nobody exported in four months is gone.

Points 1, 3 and 4 change reported numbers, so the owner decides them.

## Which law applies

**Two bodies of law meet in our journal, and for managing companies the housing rules go first.**
Source: decree 1034, [point 111](https://www.consultant.ru/document/cons_doc_LAW_154646/), edition of 25.11.2021 (No. 2033), read on 30.12.2026.
What it says: for managing companies, owners' associations and housing co-operatives with a contract with the supplier, the way the amount of heat is determined follows housing law.
For us: the first customers are managing companies. Our evidence, D-16 and D-18 rest on the decree and the methodology alone. Our copy of the decree is the edition of 23.02.2019, which lacks this sentence.
Do: name for every calculation rule which of the two it comes from. Store on the building or its contract whether the consumer falls under housing law, so that a shop or a school can follow the decree later.
Confidence: high for the text. In a ruling of 04.08.2021 (305-ЭС21-9404) the Supreme Court is said to have decided the same for a building without a working meter; we found only [retellings](https://roskvartal.ru/kommunalnye-uslugi/kak-postavschik-teploenergii-rasschityvaet-platu-uo-po-domu-bez-odpu).

**The rules are about to move.**
Source: a note at ConsultantPlus beside the decree; Minstroy's draft of 18.09.2026 ([regulation.gov.ru 171074](https://regulation.gov.ru/projects/171074/), known to us from [news](https://ion-ing.ru/news/1536-18-09-2026-minstroj-predlagaet-vnesti-izmeneniya-v-pravila-kommercheskogo-ucheta-teplovoj-energii-proveryat-uzly-ucheta-otopleniya-budut-rezhe) only).
What it says: ConsultantPlus has an edition with changes not yet in force. The draft would list the cases in which a metering unit counts as failed, define the reporting period more clearly and perhaps make the yearly checks rarer.
For us: apart from point 111, the points we use (80, 81, 86, 89 to 91, 115 to 124) read as in our copy. The methodology shows no amendment, so our copy of it is current.
Do: look at the decree again before the specification is written and before launch. Keep limits such as "six months" and "15 days" in one place in the code.
Confidence: high for today's text; whether the note and the draft belong together is not known.

## Reading window, deadline and missing days

**The building meter is read from the 23rd to the 25th, and the supplier has the readings by the 26th.**
Source: Rules 354, [points 31 "е" and 31(1) "д"](https://www.consultant.ru/document/cons_doc_LAW_114247/fe4565bc56b765620bfaaf0155a4f389e6d47371/), edition of 19.12.2025; Rules 124, point 18 "д" ([copy](https://cabinet.eskk.ru/normdocs/files/8.pdf), edition of 29.08.2024).
What it says: the managing company reads the meter every month in this window, enters the readings in a journal of building meters, shows them to a resident within one working day of being asked and keeps them for at least 3 years. They reach the supplier by the 26th unless the two agreed otherwise.
For us: this answers why periods end on the 23rd. It also gives a default for the closing day, which our form leaves empty.
Do: offer 23 as the closing day and 26 as the due day, both editable. Keep readings and journals for at least 3 years, also for a building that was archived (D-24 does).
Confidence: high for the law, medium that a given contract keeps to it: suppliers ask for the 23rd, the 25th or the 26th ([below](#what-suppliers-ask-for)).

**What the meter shows between two readings belongs to the billing month, also the days of the month before.**
Source: Minstroy, [letter 9410-ОГ/00 of 22.04.2026](https://www.consultant.ru/document/cons_doc_LAW_534609/). A ministry's letter explains the law and doesn't bind.
What it says: the consumption from one reading in the window to the next is the consumption of the billing month, whether or not the meter gives daily values, and that month's tariff applies to all of it.
For us: a period from the 24th to the 23rd is the normal case and needs no topping up to the end of the month. If one export ends on the 21st, the 22nd and 23rd aren't lost: they fall into the next period.
Do: see the next finding.
Confidence: high that this is the ministry's view.

**No rule provides for estimating days on which the meter worked but wasn't read.**
Source: Rules 354 and 124, the decree and the methodology, searched for one. On practice: a [forum thread of 2017](https://www.rosteplo.ru/forum/3/7808/) and [one of 2019](https://www.rosteplo.ru/forum/10/8420-ne-mozem-razobratsya-s-oplatoi-za-teploenergiu/).
What it says: the law estimates for a failed or missing meter and for readings that came too late, not for single days. In practice some suppliers and managing companies read on the 22nd to the 26th and add a "досчёт" up to the end of the month: the daily mean times the days left, with last month's addition taken off again. One resident reports having got it abolished. Another house is billed from the 23rd to the 22nd without any addition.
For us: D-02 and D-16 make the estimate the normal path, and D-25 then sends a corrected journal nearly every month. In the sample, 19 days and 66.56 Gcal were copied (E-01) because the archive was exported one to four days early. Where a "досчёт" is customary it uses the daily mean, not repeated days, and is settled in the next bill, not by a corrected journal.
Do: from the day after the closing day, remind the keeper to export. When a file ends early, show three ways in this order: upload a newer file, end the period on the last day read (D-17 allows it), estimate. **For the owner:** whether estimating stays the default, and whether a supplier who takes estimates wants the mean or repeated days. Our own test speaks for repeating (7 to 10 % error against 13 to 16 %), the only practice we found for the mean.
Confidence: high that we found no such rule; medium that exporting early is the whole cause, because nobody has asked the person who exports.

**Readings that come too late, or not at all, cost the building its meter for that month.**
Source: Rules 124, point 21 "в(3)" with "в(1)".
What it says: if the managing company hands in no readings in time, or twice refuses the supplier a check, the heat is the norm (норматив) times the floor area. The previous period adjusted to the weather, which [Q-01](../discovery/questions.md) names, is point 119 of the decree and points 71 and 72 of the methodology, for other consumers.
For us: a missed due day is the most expensive mistake a keeper can make, and residents pay for it. With 50 buildings it is also easy to make.
Do: make "not handed in yet, due on the 26th" the first thing the keeper sees, above every warning about numbers. The reminder goes out before the due day.
Confidence: high for the text; how strictly suppliers apply it is unknown.

## A meter that failed or whose verification expired

**An expired verification counts as a failed meter.**
Source: Rules 124, point 18(3); the decree, points 3, 14 and 118.
What it says: a meter counts as failed if it shows no results, its seals or marks are broken, it is damaged, its error is beyond the limit, its verification has expired or there are signs of tampering. A unit has several verified devices: heat calculator, flow meters, temperature sensors. In [one case of 2021](https://gkhnews.ru/1484428-istekla-poverka-normativ/) a single temperature sensor had expired, and the supplier recalculated four months by the norm. A [contract template of ТГК-14](https://zk.tgk-14.com/upload/zab/zaklyuchenie-dogovora-yur/%D0%A8%D0%B0%D0%B1%D0%BB%D0%BE%D0%BD%20%D1%81%20%D0%A3%D0%9A,%20%D0%A2%D0%A1%D0%96.docx) for managing companies goes back to the start of the calendar year (3.7). A [catalogue](https://karat.pro-solution.ru/teplovychislitel-jelf-01/) gives 4 years between verifications for the Эльф; the sensors have their own dates.
For us: nothing in our documents mentions verification or seals. We would print a flawless journal that the supplier may throw out.
Do: store for each device of a unit its kind, serial number, date of verification and the date it is valid until. Warn 90 and 30 days ahead (our proposal, no source). On the day it passes, mark the period and say what follows. Don't block closing: the supplier decides, not we.
Confidence: high.

**Passing the verification late can save the readings.**
Source: Supreme Court, review of court practice No. 3 (2020), point 25, as [reported here](https://gkhnews.ru/1484428-istekla-poverka-normativ/); Minstroy, letter 21854-ОГ/00 of 16.09.2026 on flat meters, as reported in [Stroygazeta](https://stroygaz.ru/publication/regulation/obzor-izmeneniy-zakonodatelstva-v-sfere-stroitelstva-za-sentyabr-2026-goda/).
What it says: an expired verification only makes the readings presumed wrong. If the device passes afterwards, that supports the readings since the expiry, and the consumer may ask for a recalculation. A penalty in the contract for being late stays.
For us: measured days must never be thrown away or overwritten because the meter "doesn't count".
Do: keep the readings, put the supplier's figure beside them, and let a later date of verification lift the mark. That a period can return from the supplier's figure to measured heat is already in D-16.
Confidence: medium; we read reports of both, not the originals.

**For our customers, a failed meter is replaced by its own past 12 months.**
Source: Rules 354, [point 59(1), second paragraph](https://www.consultant.ru/document/cons_doc_LAW_114247/2c89fbd61239ac65f3203353df59d3c653c9a2f8/) and [formula 6(2) of appendix 2](https://www.consultant.ru/document/cons_doc_LAW_114247/258ab675ee7f05bba9391a7b9b56a8816abf9758/), both since No. 1176 of 29.08.2024; Rules 124, point 21 "в(1)" and "в(2)". Confirmed by Minstroy's [letter 26818-ДН/04 of 05.05.2026](https://www.consultant.ru/document/cons_doc_LAW_534372/).
What it says:
- The basis is the mean daily heat for heating over the 12 months before the failure. A meter that worked for less counts with what it has, but at least 3 months of heating.
- It is multiplied by the days without the meter and adjusted to the outdoor temperature of the nearest weather station, with 20 °C indoors.
- It holds from the day of the failure, for at most six following billing months in which there is heating. After that the norm applies.
- If one meter counts heating and hot water together, the heat for hot water is taken off first.

For us: D-16 repeats days without looking at the weather, and above 15 days waits for the supplier's figure. That limit is from the decree's point 118, for other consumers. The supplier's figure as such is right: in both bodies of law the supplier bills. But a managing company could check that figure if we computed it too, and nobody else has 12 months of its daily readings at hand.
Do: keep "supplier's heat", for the days without a meter as well as for a whole period. **For the owner:** whether we compute formula 6(2) ourselves, as a check of the supplier's figure, and whether the limit of 15 days of failure stays. The computation needs outdoor temperatures, which the theme `readings-quality` looks into.
Confidence: high for the text.

**For other consumers the decree and the methodology give different limits.**
Source: the decree, points 115 to 118; [the methodology](https://files.stroyinf.ru/Data2/1/4293768/4293768408.htm), points 66, 69 and 70; Supreme Court, [АКПИ22-249 of 15.06.2022](https://www.consultant.ru/document/cons_doc_LAW_422291/).
What it says: for a failure of up to 15 days (decree) or 30 days (methodology) the basis is the daily mean of normal operation in the same period, adjusted to the weather. Above that it is the load in the contract. The court left the points of the methodology in force and saw no contradiction.
For us: this matters once a customer isn't a managing company. The methodology's formula 8.5 also divides by the difference at the coldest design temperature instead of that of the measured days. With −6 °C outside and −25 °C as design temperature (example values) it gives 26/45, or 58 % of the daily mean. [Practitioners](https://www.rosteplo.ru/forum/4/18495-raschet-teplovoi-energii-za-vremya-neispravnosti-teploschetchika/) object to the same thing.
Do: don't build it now. If it is built later, get the supplier's own worked example first.
Confidence: high for the texts, medium for our reading of the formula.

**The keeper has one day to report a fault.**
Source: the decree, points 86, 89 and 90 ([operation](https://www.consultant.ru/document/cons_doc_LAW_154646/cc3ea89e3bed9b2e6de9821cf6c9825c2e3a971f/)).
What it says: on noticing a fault the consumer tells the servicing firm and the supplier within a day, draws up an act signed by both, and hands it over with the report. If the notice is late, the heat of the whole period is calculated instead of measured. The moment of failure comes from the meter's archive, and without one from the last report.
For us: a file with several days of 0 hours or a fault code may be the first the keeper hears of it. We only ask for a cause at closing, up to a month later.
Do: say at import that this looks like a fault and that the supplier has to know within a day. Record the date of the notice and keep the act as a file with the period. An export once a week would find faults in time, so say that too.
Confidence: high for the text. For managing companies it works through the contract, which we haven't seen.

## Lost hours

**Point 61 covers all abnormal hours. It knows no threshold and no chosen cause.**
Source: the methodology, points 56 to 62; the decree, points 122 to 124.
What it says: abnormal hours are all hours of the period minus the hours of normal operation. They have kinds: flow below the minimum or above the maximum, temperature difference too small, fault or reversed flow, no power, no water. The correction is measured heat ÷ hours worked × abnormal hours. While the flow is outside its limits the meter goes on counting heat; in the other cases it doesn't. Time without water, if the meter knows it, is set apart and no heat is computed for it.
For us: applied to every lost hour, the point gives 9.17 Gcal over the 13 sheets: 8.82 in June, 0.35 in all the others. Losses of up to one hour make about 0.23 Gcal, 0.02 % of the reported heat. So the threshold is harmless in money, but a supplier who follows the text gets another number than we do.
Do: show the hours by kind and code, not just their sum. **For the owner:** drop the threshold, or keep it and have the supplier confirm it.
Confidence: high for the text. One warning of our own: where a meter goes on counting at low flow, the formula adds heat for hours whose heat is counted already. For the Эльф we don't know which it does.

**The courts disagree on whether abnormal hours add heat for a managing company.**
Source, for it: Supreme Court, [АПЛ21-473 of 16.12.2021](https://rulaws.ru/acts/Apellyatsionnoe-opredelenie-Apellyatsionnoy-kollegii-Verhovnogo-Suda-RF-ot-16.12.2021-N-APL21-473/), on a managing company's claim. Against it: rulings of several circuits collected by [ЖКХ Ньюс, 04.01.2023](https://gkhnews.ru/1484459-pogodozavisimaya-avtomatika/).
What it says: the Supreme Court upheld point 61 as a special rule for abnormal situations. The circuit courts hold that a recorded situation alone is no reason to add heat: the supplier needs an act signed by both sides, and one court doesn't apply the methodology to managing companies at all. The case described there is a temperature difference below 3 °C in warm weather.
For us: this is our summer. The sample has 20 real days with a difference below 3 °C: 7 idle ones in June, 10 in July and August, 3 in early October. Of its 34 days with lost hours 24 carry the code `Tпод_Тобр`. No code in either file names a fault or a loss of power.
Do: keep "heat was off, nothing is corrected" as a possible answer, and ask for the act that supports the cause. Show the correction apart from the measured heat, so that both sides can argue about it. **For the owner:** whether an act is required or only asked for. We suggest asking.
Confidence: high that both lines exist. Which one the courts of the Far East follow: one case from Yakutia (А58-12066/2018) is among those against.

**The limit of 15 days is counted in time, and low flow doesn't count towards it.**
Source: the methodology, points 58 and 62.
What it says: if the time with a small temperature difference, a fault or no power exceeds 15 calendar days in the period, consumption is calculated. Flow below the minimum for more than 30 % of the period, or above the maximum for more than 10 %, lets the supplier demand another meter and calculate until then, unless the network itself was disturbed.
For us: D-16 counts days that have the cause `meter_failed`. Our own example of 16 days with 12 lost hours each is 192 hours, or 8 days, well below the limit of 360 hours. June 2026 lost 27.5 % of its hours, nearly all with the code for low flow, just under the 30 %.
Do: count hours. Warn as the 30 and 10 % come near, because then the supplier may ask for another meter. **For the owner:** the change from days to hours.
Confidence: high for the text; that it applies to managing companies is as open as point 61.

**The correction stays apart from the reading.**
Source: the methodology, point 60, formula 7.3; [МОЭК's technical conditions](https://www.moek.ru/d/textpage/d2/210/tipovye-tekhnicheskie-usloviya.pdf).
What it says: heat of the period = measured heat + losses between the boundary and the unit + correction + heat lost with leaks. МОЭК wants the running totals at the start, at the end, and their difference.
For us: D-33 is right. But the losses and the leaks are missing from our total, and the supplier adds them from the contract. Our "Тепло за период всего" can therefore differ from the bill.
Do: name the total so that nobody takes it for the billed amount, or add a field for the losses in the contract.
Confidence: high.

## What suppliers ask for

**There is no national form. The contract and the project of the metering unit decide.**
Source: the decree, points 44 "л", 80 and 81.
What it says: the project of the unit contains the forms of its report sheets. The consumer signs the report and hands it in by the contract's deadline, on paper, electronically or through a dispatch system, as the contract says. On request the supplier owes its calculation within 15 days of the report.
For us: the sample's form is one of many, which supports D-12 and templates. The right to the supplier's calculation is the lever for keepers who don't understand a bill.
Do: when a customer comes with a new form, ask for the project of the unit first. Offer the request for the calculation as a ready letter later.
Confidence: high.

**Published requirements agree on the core and differ in day, file and paper.**
Source: contracts and forms of the suppliers named here, read in December 2026; not all say from when they are.

| Supplier | Readings, deadline | Form |
| --- | --- | --- |
| [En+, Volga](https://teplo-volga.enplus.ru/upload/iblock/d1d/tnpm854rgdsvc3uc1t2t1it8zema1zq5.pdf) | by the 26th, a second reading on the 10th | its own Excel form by email. If the file fits, no paper; if not, a signed paper by the 1st |
| [РИЦ](https://ricso.ru/upload/medialibrary/82b/tipovaya-forma-dogovora-teplosnabzheniya-dlya-ispolnitelya-ku-_uk_-tszh_.pdf), for managing companies | state at 00:00 on the 23rd to 25th, by the 26th | the Excel report **of the heat calculator itself**, and a second sheet with the contract and calculator numbers |
| [ОРК, Nizhny Novgorod region](http://www.ork.heat52.ru/sysfiles/files/TSO-UK-.pdf) | on the 23rd by telephone, by the 25th in writing | signed report and a copy of the journal |
| [Теплоэнерго, Stavropol](https://gupsktek.ru/upload/iblock/7ba/zldub58uimqf20bdxj147pva8a03t5et/06-Dogovor-teplosnabzheniya-MKD-_Upr_TSZH_ZHSK-_-2024.pdf), 2024 | meeting on the 26th | act, copy of the journal, the device's own records. Who doesn't come gets a one-sided act |
| [МУПЭС](https://mupes.ru/teplovaya-energiya-i-teplonositel/uchet-teplovoj-energii-i-teplonositel/) | 23rd to 25th | running totals with the daily archive; [its sheet](https://mupes.ru/wp-content/uploads/2018/03/%D0%92%D0%B5%D0%B4%D0%BE%D0%BC%D0%BE%D1%81%D1%82%D1%8C-%D1%83%D1%87%D0%B5%D1%82%D0%B0-%D1%82%D0%B5%D0%BF%D0%BB%D0%BE%D0%B2%D0%BE%D0%B9-%D1%8D%D0%BD%D0%B5%D1%80%D0%B3%D0%B8%D0%B8-%D0%B8-%D1%82%D0%B5%D0%BF%D0%BB%D0%BE%D0%BD%D0%BE%D1%81%D0%B8%D1%82%D0%B5%D0%BB%D1%8F.pdf) has masses, pressures and both signatures |
| [Приморская генерация, Vladivostok](https://primamedia.ru/chat/1059/), 2017 | by the 25th | nothing published that we could reach |
| [Примтеплоэнерго, Primorye](https://primgorod.ru/novosti/6725-kgup-primteploenergo-o-raschetah-za-potreblennuyu-teplovuyu-energiyu.html) | 20th to 25th; later days go into the next bill | nothing published that we could reach |

For us: the columns the sample leaves empty are filled elsewhere. En+ wants temperatures, volumes, masses, their differences, heat, hours, the code of the abnormal situation, sums, means, cold water temperature, the flows of the contract and the serial number. МОЭК also wants the hours below and above the flow limits. Two suppliers want the device's own report beside or instead of a journal.
Do: a template can place all of these. Give the original meter file out with the journal in one step. Let a template say whether it is printed and signed or sent as a file. D-20 stays right for the sample's supplier until that supplier answers.
Confidence: high for the documents linked, low that Vladivostok's supplier is like any of them.

**Mass is what the rules ask for, cubic metres are what people read.**
Source: the methodology, points 22 and 32; En+ and МОЭК as above.
What it says: the meter should register mass in tonnes, from volume and density. En+ and МОЭК want volume and mass side by side.
For us: D-19 is right. Showing both also answers the question that will come when the tonnes suddenly drop by 2.8 %.
Do: print m³ and t in the first form, each under its own unit.
Confidence: high.

**For a closed system a plain mean of temperatures is allowed.**
Source: the methodology, points 20, 32 and 36.
What it says: point 20 defines the mean weighted by mass, point 36 asks for it in open systems. For the consumer's meter in a closed one, point 32 says only "mean value". МОЭК asks for the weighted one.
For us: D-34 can be defended if the building's system is closed. The difference isn't small: about 58 °C against 61.5 °C for November's return.
Do: let the template choose plain or weighted, plain by default, and name the kind on the paper.
Confidence: medium; which system the sample's building has is not known.

## What else the keeper answers for

**The daily archive holds 128 days, the hourly one 40.**
Source: [manual of the Эльф, 421541.009 РЭ](http://www.encont.ru/files/elf_manual.pdf), edition 2.13 of 2009, section 1.3.2.2.
What it says: the device keeps 960 hours, 128 days and 37 months. The hourly archive also says which channel had an abnormal situation and why.
For us: this limits D-02. Real readings can replace an estimate for about four months. On 30.12.2026 the daily archive goes back to about 24.08.2026, so the daily values of the 63 days without a journal (E-07) are gone from the device. The monthly ones may still be there. Lost hours can be explained only within 40 days.
Do: put the depth of each archive into the device profile. Warn while an estimated day can still be read. Ask for the hourly archive when a day lost hours. Ask the customer for the monthly archive of spring 2026.
Confidence: medium; the manual is from 2009, and the device may have newer firmware.

**The unit's papers decide whether its readings count.**
Source: the decree, points 61 to 73, 91 and 92; [review of court practice](https://consultantkhv.ru/periodika/gazeta-vernoe-reshenie/vypusk-02/obobshchenie-sudebnoy-praktiki/), 2017.
What it says: a unit counts from its act of admission. It is checked before each heating season, after a verification or repair, and at least once a year, each time with an act. Courts are split on whether a missing yearly check disqualifies the meter; the review favours the meter.
For us: after a meter is replaced (D-35), the days until the new act are calculated, not measured. We don't ask for the act.
Do: store the acts as files with the unit, with date and number: admission and yearly check. Remind before the heating season. No blocking.
Confidence: high for the duty.

**A new device counts from the day its act is signed, and there is no rule of its own for replacing one.**
Source: the decree, points 61 to 73 and 86, in our [copy](https://files.stroyinf.ru/Data2/1/4293776/4293776970.htm), read on 31.12.2026 through a summary with short quotations.
What it says: the act of admission is the ground for commercial metering from the date it is signed (68). A unit with faults doesn't count until they are gone (72). From the moment a meter fails, the heat is calculated (86). After a repair or a verification the unit is checked again, with an act (73). How the readings of the old and the new device are joined isn't said.
For us: the days between two devices belong to the supplier's calculation, as D-35 leaves them out of our journals. The 63 days of spring 2026 (E-07) are such a case, and nobody has told us what was billed for them.
Do: advise to take the opening readings on the day of the act, and name the gap's days so that the keeper can ask the supplier for their heat.
Confidence: medium; we haven't read the act of a real replacement.

**The same data goes into ГИС ЖКХ.**
Source: [Minstroy's order 79/пр of 07.02.2024](https://www.garant.ru/products/ipo/prime/doc/408533791/), chapter XI, in force until 01.09.2030.
What it says: the managing company posts for each building meter its serial number, type, state (working, faulty, away for verification), date of the last verification and act of admission, by the 1st of the month after a change.
For us: whoever keeps the meter's papers with us has all of it ready.
Do: use the same fields and states, so that they can be copied or exported later. Build no connection now.
Confidence: high for the duty. Amendments were drafted in October 2025; we did not check whether they were adopted.

**Several meters of one building count only together.**
Source: Minstroy, letter 21203-ОГ/00 of 10.09.2026, as reported in [Stroygazeta](https://stroygaz.ru/publication/regulation/obzor-izmeneniy-zakonodatelstva-v-sfere-stroitelstva-za-sentyabr-2026-goda/).
What it says: meters that together cover a whole building form one building meter; a part of them alone doesn't count.
For us: we make one journal per metering point and never add them up. If one of three points is missing, nothing says that the building isn't finished.
Do: show the building's total and its state over all points: finished when each one is.
Confidence: medium; we read a report of the letter.

**The date of verification is public.**
Source: [ФГИС «Аршин»](https://fgis.gost.ru/fundmetrology/cm/results/), the state register of verifications.
What it says: anybody can look up a device by number and see until when its verification is valid. A [third party](https://reestr-reestrov.ru/r/fif-oei-arshin/) describes an open interface.
For us: keepers could get the date without typing it. We looked up no customer's meter, because its number belongs to the customer.
Do: link to the register beside the field. **For the owner:** whether we may later query it with customers' serial numbers.
Confidence: high for the register, low for the interface, which we didn't try. Tried since: [below](#looking-a-device-up-in-the-register).

### Looking a device up in the register

Added on 31 December 2026 for the area `first-day`.

**The register answers a program without a key, and a careless question gets a wrong answer.**
Source: our own requests to `https://fgis.gost.ru/fundmetrology/eapi/vri` on 31 December 2026, about ten, with numbers that the register itself had listed and none of a customer; a [description by others](https://reestr-reestrov.ru/r/fif-oei-arshin/), which is not the operator's.
What it says:

- The answer is JSON with type, modification, serial number, day of the verification (`verification_date`), last valid day (`valid_date`) and whether the device passed (`applicability`). One verified on 23.10.2025 for four years has 22.10.2029: the last day still counts.
- **Numbers stand there as the laboratory wrote them**: `№20135532`, `№ 4013013`, `С97687`, a pair of sensors as `№9537/9537А`. The bare number finds nothing; `*20135532*` finds it.
- **A number alone isn't a device.** `*97687` matched 456 devices verified in 2025, scales and thermometers among them; with the type `СПТ941*` it was one.
- **Without a year only the current one seems to be searched.** `*20135532*` found nothing without a date, 2 devices with `year=2025`, and 8 with a span from 2021 to 2026. A verification holds four years, so ask with a span.
- A device that failed has `applicability: false` and no last valid day.
- Search by number took about 3 seconds, by type 0.3. Several third parties name a limit of 2 requests a second; we didn't test it.

For us: D-46 can be built. The type is needed beside the number, and a person has to pick the device once.
Do: search with the number between asterisks, the type and a span of six years; let the keeper choose; afterwards look for the same type and number by itself. Be polite: one request at a time for all customers. Expect that it is down at times.
Confidence: high for what we saw, medium that it stays so: we found no promise by the operator, and we haven't read its manual.

## The questions of `questions.md`

That file belongs to `/discover`, so the answers stand here for step 3.

| Question | Best answer from the texts | Still open |
| --- | --- | --- |
| Q-01 estimate | No rule for days that merely weren't read. Read again or end the period earlier. A failed meter: mean of 12 months with weather, up to six billing months with heating | whether this supplier takes an estimate at all, and which |
| Q-03 last day | The window of the 23rd to 25th in Rules 354. The hint from 2017 in the question is right: it speaks of managing companies and building meters | the day in the contract |
| Q-04 split Octobers | Not proven. Heating is billed apart from hot water and only for days with heating, which would explain a split. The heat doubles within two days at both splits. But the city's published starts, [17.10.2025](https://primamedia.ru/news/2256745/) and [12.10.2026](https://www.newsvl.ru/vlad/2026/09/30/240654/), are later than 30.09.2025 and 06.10.2026 | ask the keeper; don't tie the split to a published date |
| Q-05 lost hours | Point 61 for all of them; courts want an act | what this supplier does with a code alone |
| Q-06 tonnes | Mass is required, volume beside it is usual | whether the change needs a word in advance |
| Q-07 way to the supplier | The contract decides; often a file by email is enough | this contract |
| Q-08 returned journals | No list of reasons is published. The rules name late or missing readings, expired verification, broken seals and unreported faults, En+ a wrong or incomplete file | how often, and how a corrected journal is taken |
| Q-20 closing reading | Keep the correction apart | nothing that blocks us |
| Q-21 mean temperatures | Plain is allowed in a closed system | what the supplier prefers |

## Assumed so far without a source

These stand in our documents as if they were known. Each is treated above, except the last.

- Estimating is the normal answer to a missing last day, and repeated days are the way to do it.
- 15 days is the limit for managing companies too, and a day with a loss counts as a day.
- A loss of up to one hour doesn't matter, and a person's word settles the cause.
- The supplier's heat always replaces a whole period, never single days.
- A meter that sends numbers is a meter that counts: nothing on verification, seals, acts or notices.
- An old day can always be exported later.
- A journal can be corrected after the month was billed. Found: nothing for or against.

## Looked for and not found

- A form or a model contract for managing companies from Приморская генерация, ДГК or Примтеплоэнерго. Their sites didn't answer or refused us from here. Somebody in Vladivostok may simply be able to open [dvgk.ru](https://dvgk.ru/) and primtep.ru.
- The act that makes the changes to the decree which are not yet in force, and the text of the draft of September 2026.
- Any rule or practice for a corrected report after the bill, which D-25 will produce.
- Any published count of returned journals, or of the reasons.
- The full text of ruling 305-ЭС21-9404 and of the letters we cite from newspapers.
- What the Эльф does with heat at low flow, and what its second status and hours are (Q-15). The manual says that running time is kept per channel, so the second pair may belong to another channel. That is a guess.

## Questions only people can answer

**The owner**
1. Is estimating the first way or the last one, after a new export and an earlier end of the period (D-02, D-16)?
2. Does the limit of 15 days of failure give way to the housing rule, and do we compute that rule as a check (D-16)?
3. Lost hours: threshold, days or hours, act asked for or required (D-18)?
4. May we look up customers' meters in the state register?

**The first customer**
1. On which day do you export the archive, and what keeps you from doing it on the 24th?
2. Please send the contract's section on metering, the project of one unit, the last verification and the act of admission.
3. Is the heating system open or closed, and does the meter count hot water too?
4. What happened in spring 2026, and can the monthly archive still be exported?

**The supplier**, in writing
1. Which day and which form, paper or file?
2. The meter works but the last days were not read: what do you accept?
3. Which codes of abnormal situations do you correct, from how many hours, and do you need an act?
4. How do you take a corrected report for a month that is already billed?
