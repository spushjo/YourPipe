# How to tell that a reading is right, wrong or missing

Research of 30 December 2026, for whoever writes the specification and builds from it. It changes no decision: what it says against one is marked **For the owner**.

A "closed" heating system returns all its water to the supplier. In an "open" one people draw hot water from the pipes, so less comes back. "VEE" is what electricity companies call the whole job: validation, estimation, editing. Temperatures of the outdoor air are daily means for Vladivostok.

## What changes for our product

1. **Our main check would question every day of many buildings.** It computes heat as if the system were closed. We tried it on public reports from a managing company in Vladivostok: on three of five meter inputs it asks on 7 days of 7, and nothing is wrong with them. The product has to know how a meter computes its heat.
2. **The most verified meter in the country probably can't be read.** The reports of the ВКТ-7 that we found in Vladivostok give tonnes and no cubic metres. Our profile demands cubic metres and ignores tonnes. Even an Эльф-03 can be set to archive tonnes.
3. **Don't correct a short estimate for the weather.** From one day to the next this building's heat doesn't follow the outdoor temperature at all. With the correction, the estimate of one to four missing days misses by two to four times as much as D-16 does. Over a whole month it helps.
4. **A gap in the middle isn't a gap at the end.** Where the days after it are known, use both sides: the error falls from about 7 to 5 %. Where the meter gives running totals, nothing has to be estimated: the totals say what the gap used.
5. **A meter that stood still looks like a bad file.** Its days come without values. We would refuse the lines and then either estimate them or hold back the whole file. The truth is "0 hours worked", and that needs a cause.
6. **Our checks are quiet where they should be.** On all 366 days none of them gives a false alarm. Four more cost nothing, among them one that finds the start of heating. Most of the textbook ones would only make noise here.

Points 1, 2, 4 and 5 touch reported numbers or stored data, so the owner decides them.

## How others do it

**Electricity: a failed check asks a person, and an estimate is never made from estimates.**
Source: California, [Standards for validating, editing and estimating](https://files.cpuc.ca.gov/wkgrp/wk-group/opmanual/pdf00014.pdf), print of 29.07.1998, sections 3.4 to 4.2.
What it says: read the meter again first. If the value stays, a person looks at it: with a reason it counts as "verified", without one it is estimated. For every interval the failed check and the way of estimating are recorded. A gap of up to 2 hours is a straight line between its neighbours, a longer one the mean of the three nearest like days, also later ones. A customer who fails the same check for three months gets limits of their own.
For us: refuse, ask and note, the answer with a reason, and estimating only from real days are the same idea. We lack two things: which way of estimating was used, stored with the day, and limits for a single meter.
Do: store the way with each estimated day. Let a check be switched off for one meter, with a reason, after the same question was answered several times.
Confidence: high for the text. That it fits heat is our judgement.

**What doesn't carry over from electricity.**
Source: as above; [PNNL-24331](https://pnnldoc.pnnl.gov/main/publications/external/technical_reports/PNNL-24331.pdf), 2015, sections 2 and 3, made for reports on army buildings and not for bills.
What it says: PNNL replaces zeros and very large values without asking, fills gaps with the same weekday of the week before, up to 45 days, and doubts a data set with more than 25 % estimates.
For us: weekdays mean nothing to a radiator, and zero is right while the heat is off: seven days in June. Nothing may be replaced without asking, because people pay by these numbers. What does carry over is the sum check, below.
Do: leave weekdays, automatic replacement and spike rules out.
Confidence: high.

**Heat: the errors arise on the way from the meter, not in it.**
Source: Schaffer, Tvedebrink, Marszal-Pomianowska, [Three years of hourly data from 3021 smart heat meters](https://www.nature.com/articles/s41597-022-01502-3), Scientific Data, 2022; Calikus and others, [heat load patterns in Sweden](https://arxiv.org/pdf/1901.04863), 2019.
What it says: the Danish authors removed no outliers, because the meter checks itself and an odd value is more likely the heating than the measurement. Their real errors were a meter assigned to two customers, the hour of the clock change, and 6 falling totals in some 80 million rows. They filled gaps and scaled them, so that they add up to the running total. The Swedish authors threw out meters that repeat the same value for two days.
For us: this is the best support for having no check on jumps. It also says where to look: the right meter, the right day, totals that only rise, values that stand still.
Do: keep the order of our effort: file, meter and day first, the size of a value last.
Confidence: high for both; they clean data for research, not for bills.

**The trade: ЛЭРС УЧЁТ checks daily heat with about twenty rules.**
Source: ЛЭРС УЧЁТ, [list of abnormal situations](https://docs.lers.ru/manual/analysis/incident-types.html).
What it says: among them are hours below 24, the balance of the pipes in per cent, a volume of 0 while the water is hot, a value that moves by less than 0.0001 in three days, a deviation from the mean of the days before, and supply temperature against the supplier's chart. Without a model it takes 2 % as the error of each flow meter. Limits are set for each point.
For us: the only list we found that is made for this job. We tried what our files allow, below.
Do: adopt the balance of the pipes and the value that stands still.
Confidence: high for the manual, read through a summary. It doesn't say how often each rule fires.

## Our checks, tried on real days

**What each candidate would have said.**
Source: our own count on the [332 days of the journal and the 34 of the export](../discovery/evidence.md#candidates-for-further-checks). 19 days of the journal are copies, so a check that finds those is right.

| Check | Journal | Export | Verdict |
| --- | --- | --- | --- |
| the present ones, without `repeated_day` | 0 | 0 | keep, but see the next finding |
| `repeated_day` | 19 | 0 | keep: exactly the copies |
| heat against volume and temperatures, at 3 % and 0.03 Gcal instead of 5 % and 0.05 | 0 | 0 | adopt for closed systems |
| balance of the pipes above 2 % | 0 | 0 | adopt, as a note |
| supply or return temperature equal to the day before | 4 | 0 | adopt as a note after 3 days, where it stays silent: three are copies, one is chance |
| hours lost without a code, or a code with 24 hours | 0 | 0 | adopt for files: it finds a wrong profile |
| heat 50 % above or below the day before | 3 | 0 | adopt as an offer to split the period |
| volume 30 % off the day before | 12 | 2 | reject |
| heat 30 % off the mean of 7 days | 21 | 0 | reject |
| volume 30 % off the mean of 7 days | 40 | 9 | reject |
| volume five median deviations off (Sweden) | 5 | 0 | reject |
| temperature difference below 3 °C | 20 | 0 | no check: this is summer. The code says it already |
| hours below 24 | 34 | 1 | no check: `periods` asks for causes |

For us: November's change of mode sets off both limits of 30 % on volume and none on heat. So the rule against checks on jumps is right for volume, and the reason it gives holds.
Do: take the verdicts over. The limits are ours, tried on one closed building.
Confidence: high for the counts, medium that they hold for other buildings.

**The heat check assumes a closed system.**
Source: three public reports made with a ВКТ-7: two of a managing company in Vladivostok ([May 2023](http://www.uksr.ru/data/pu/%D0%9E%D0%9E%D0%9E%20%D0%A3%D0%9A%20%C2%AB%D0%A1%D1%82%D0%BE%D0%BB%D0%B5%D1%82%D0%B8%D0%B5%C2%BB/%D0%A7%D0%BA%D0%B0%D0%BB%D0%BE%D0%B2%D0%B0/10/2023.05.01%20%D0%BF%D0%BE%2007.pdf), [January 2022](https://www.uksr.ru/data/pu/%D0%9E%D0%9E%D0%9E%20%D0%A3%D0%9A%20%C2%AB%D0%A1%D0%B5%D0%B4%D0%B0%D0%BD%D0%BA%D0%B0%C2%BB/%D0%A1%D0%B5%D1%80%D0%BE%D0%B2%D0%B0/9/2022.01.17%20%D0%BF%D0%BE%2023.pdf)) and one [from elsewhere](https://xn----dtbgtcqdid6b2f.xn--p1ai/upload/iblock/3b4/34%20%D0%BC%D0%BA%D1%80.,%20%D0%B4.%2011%20(%D1%83%D0%B7%D0%B5%D0%BB%202)%20(1).pdf), November 2022.
What it says: our formula is supply mass × (t1 − t2) ÷ 1000. A meter in an open system computes (M1 × (t1 − tc) − M2 × (t2 − tc)) ÷ 1000, with tc for the cold water. We used 5 °C for it, our guess. The table shows on how many days the check asks at today's limits.

| Input | Days | Water that didn't come back | Our formula asks | Open formula asks |
| --- | --- | --- | --- | --- |
| May, first entrance | 7 | 4 to 14 % | 7 | 0 |
| May, second entrance | 7 | 4 to 50 % | 7 | 0 |
| January, hot water | 7 | 18 to 24 % | 7 | 0 |
| January, heating | 7 | 0.2 to 0.5 % | 0 | 0 |
| November | 15 | 0 % | 0 | 0 |

An example, 4 May 2023: 36.33 t in, 32.28 t back, 55.03 and 48.87 °C. The meter says 0.40 Gcal, our formula 0.22, the open one 0.40.
For us: a keeper with such buildings would have to answer a question for every day of the month before closing. Nothing in our documents knows open and closed. The sample's meter is closed: its heat column, `Q1_под`, is supply volume × density × difference by the [maker's manual](http://www.encont.ru/files/elf_manual.pdf) (table 1.4), and the two pipes agree within 1.4 %.
Do: store for each metering point which formula the meter uses, and the cold water temperature set in it. Until that is known, let the check stay silent. The first file can suggest the answer, because only one of the formulas fits. **For the owner:** whether open systems belong in the first version. Mean temperatures (D-34) and the estimate of the return volume depend on it too.
Confidence: high for the arithmetic; how many of our customers' buildings are open is unknown.

**The balance of the pipes has a limit in the rules, and it isn't 2 %.**
Source: [the methodology](https://files.stroyinf.ru/Data2/1/4293768/4293768408.htm), points 92 and 115; decree 1034, searched in our [copy](https://files.stroyinf.ru/Data2/1/4293776/4293776970.htm).
What it says: for a closed system a difference counts only when it is larger than the errors of both flow meters together. For the class common in buildings each may be off by 2 % and more, at most 5 %. Below that, the leak is zero. If **more comes back** than went in, by more than this sum, the flow meters must be checked and the heat of the period is calculated, not measured. The 2 % that a [service company ascribes to the decree](people-and-alternatives.md#what-goes-wrong-in-their-words) aren't in it.
For us: we compare volumes. The return is colder and denser, so masses are the honest comparison. A return that is too large is more serious than our text says: the supplier may throw out the whole period.
Do: compare masses, for a day and for the period. Closed system: a note above 2 %, a question above 4 %, in both directions. Open system: a question only when more comes back than went in, by over 4 %. This replaces `return_above_supply` and `supply_above_return`.
Confidence: high for the rule. The 4 % is twice the smallest error of class 2. The true sum depends on the flow meters, which we don't know.

**A balance of exactly zero can be made by the meter.**
Source: manual of the [ВКТ-7](https://optima-t.ru/wp-content/uploads/2016/04/VKT-7-RJe-red5_4_A4.pdf), 4.4.6; of the [ТВ7](https://optima-t.ru/wp-content/uploads/2016/04/TV7-Rukovodstvo-po-ekspluatatsii-red.2.03A4.pdf), `Контр.dM`.
What it says: both can be set to replace the two masses by their mean when they differ by less than a limit of up to 4 % of their sum. The volumes stay as measured. In the November report both masses are 227.02 t, with volumes of 230.13 and 229.65 m³.
For us: equal masses prove nothing, and they aren't an error either.
Do: no check for equal masses. Compute the balance from the volumes where a file has both.
Confidence: high.

**The start of heating shows itself.**
Source: our own count.
What it says: heat changed by more than half from one day to the next three times: +65 % on 29 September 2025, +97 % on 5 October 2026, +140 % on 3 June 2026. The first two are the days before both October splits. The third is the meter's return after its idle days.
For us: the keeper splits the period by hand (D-17, Q-04), and nothing reminds them.
Do: show a note, "Похоже, включили отопление", with the way to split. It must not stop closing. It speaks against the sentence that no check on jumps may be added, so narrow that sentence to volume.
Confidence: medium: two starts of heating, one building.

**Last year is the better yardstick than last month.**
Source: California as above, 3.5.1; our own count.
What it says: compare the daily mean with the same month last year, else with the month before, and ask beyond 50 %. Ours: against the period before, 3 of 13 changes are beyond 50 %, all of them heating going on or off. Against last year, the three periods we can compare differ by −8 to −12 %.
For us: the [pages research](working-pages.md) asks to show the change from the month before. That changes with the season; last year doesn't.
Do: show last year's heat per day where there is one, otherwise the month before. No warning.
Confidence: medium; three comparisons.

**A sum check catches what no daily check sees.**
Source: California, 3.4.3; the reports above.
What it says: the days between two readings must add up to the difference of the running totals. The reports of the ВКТ-7 print those totals. In the one of January, 2 125.40 t match to the hundredth. In the one of November the hours don't: the days add up to 398, the meter's own counter says 374. The first line claims 24 hours worked **and** 16 hours without counting on one day, with a return temperature of −144.3 °C.
For us: we never compare a file with its own totals. The Эльф-03's daily file has none, but the device shows them.
Do: where a file has totals, check the days against them. Refuse a day whose hours worked and hours without counting exceed 24. For the Эльф-03, offer an optional field at closing: the running total read from the device.
Confidence: high for the finding, low that keepers would fill in the field.

**A tighter heat check helps a little against typing slips.**
Source: our own test, after the [earlier one](../discovery/evidence.md#typing-slips-and-the-checks).
What it says: at 3 % and 0.03 Gcal the checks stop 53 % of slips instead of 50 %. The largest wrong heat that passes falls from 0.33 to 0.14 Gcal. Two closed inputs from other meters stay within 0.3 %.
Do: use it for closed systems. For open ones leave 5 %, because the cold water temperature is uncertain: the hot water input is off by up to 3.4 %.
Confidence: high.

**A number can be a constant the meter put in.**
Source: manuals of the [КАРАТ-307](https://eldis24.ru/upload/iblock/9b7/%D0%A0%D1%83%D0%BA%D0%BE%D0%B2%D0%BE%D0%B4%D1%81%D1%82%D0%B2%D0%BE%20%D0%BF%D0%BE%20%D1%8D%D0%BA%D1%81%D0%BF%D0%BB%D1%83%D0%B0%D1%82%D0%B0%D1%86%D0%B8%D0%B8%20%D0%A2%D0%B5%D0%BF%D0%BB%D0%BE%D0%B2%D1%8B%D1%87%D0%B8%D1%81%D0%BB%D0%B8%D1%82%D0%B5%D0%BB%D1%8C%20%D0%9A%D0%90%D0%A0%D0%90%D0%A2-307%20%D0%A0%D0%AD%20%D0%A7%D0%B0%D1%81%D1%82%D1%8C%20I.pdf), 1.2.6, by the maker of the Эльф; [СПТ941](http://www.kipspb.ru/upload/manuals/Pasport_spt-941.pdf), section 7; ВКТ-7, 4.4.
What it says: when a sensor leaves its range, these meters can be set to go on with a constant from the contract. The КАРАТ-307 then keeps counting hours as normal and only marks the data. With other settings it stops, or records nothing at all.
For us: a day with 24 hours can hold numbers that nobody measured. "Hours lost" depends on a setting. We read hours as if they always meant the same.
Do: let a profile mark codes that mean "a constant was used". Show such a day as not fully measured and never estimate from it.
Confidence: high for these models. The Эльф's manual of 2009 doesn't mention constants.

## Estimating a missing day

**For the last days, repeating and the mean of three full days are equally good.**
Source: our own test on [every possible gap](../discovery/evidence.md#every-possible-gap-estimated) of the heating season, not only the ends of the sheets. Sum of the errors without their signs, divided by the real heat.

| Way | 1 day | 2 | 3 | 4 | 7 | 15 |
| --- | --- | --- | --- | --- | --- | --- |
| repeat the last days (D-16) | 5.2 % | 6.7 % | 7.5 % | 8.2 % | 10.3 % | 12.2 % |
| repeat only the last day | 5.2 % | 6.0 % | 6.5 % | 7.2 % | 8.8 % | 12.1 % |
| mean of the last three full days (ЛЭРС) | 6.6 % | 7.0 % | 7.5 % | 7.9 % | 9.3 % | 12.3 % |
| mean of the last seven days | 8.2 % | 8.4 % | 8.7 % | 9.0 % | 10.3 % | 12.7 % |
| mean of the period so far | 11.3 % | 11.5 % | 11.8 % | 12.1 % | 12.7 % | 14.2 % |
| the same, corrected for the weather | 20.5 % | 19.5 % | 18.2 % | 17.0 % | 14.5 % | 12.3 % |

What it says: the newest days know most. None of the first four leans to one side by more than 2 %. In summer the first three lie between 7 and 9 % for up to four days. Two missing days in thirty make an error of about 0.5 % in the month's heat. For comparison: with 14 °C between the pipes, the methodology allows the meter itself about 4 % (point 115).
For us: D-16 needs no change for accuracy. This confirms the [earlier test](people-and-alternatives.md#the-last-days-of-the-month): the supplier's habit may decide.
Do: keep the way as a setting of the supplier's form. Say the usual error on the page, so that nobody fears or trusts an estimate too much.
Confidence: high for this building, unknown for others.

**For days missing in the middle, use both sides.**
Source: the same test, all seasons.
What it says: the mean of the day before and the day after misses by 4.2 to 5.2 %, repeating by 5.6 to 8.2 %. In the heating season the gain is larger, 3.7 to 4.7 against 5.5 to 8.4 %. In summer it turns round, 7.5 to 9.2 against 6.1 to 7.1 %, because the meter's return from its idle week lies in it. California also takes days from both sides, and so does [German law](https://www.gesetze-im-internet.de/avbfernw_rmev/__21.html) for a failed heat meter (§ 21 AVBFernwärmeV: the periods before and after, or last year).
For us: D-16 looks only back, for every gap. Days in the middle go missing through refused lines or a file nobody exported.
Do: **For the owner:** let a gap with real days on both sides take the mean of both neighbours.
Confidence: medium; one building, and none of its real gaps lies in the middle.

**With running totals there is nothing to estimate in the middle.**
Source: Schaffer and others as above; our data rules of that day, now [What running totals are good for](../spec/meters/kinds-of-metering.md#spreading-a-gap-with-running-totals).
What it says: the Danish authors knew what a gap had used, because the total after it includes it. They only spread it over the days.
For us: our rule says a day whose predecessor has no total has no value and counts as missing. So it would be estimated, although the period's sum is known exactly.
Do: take the difference of the totals for the whole gap, spread it evenly, mark the days as "spread" and not as estimates. Nothing needs settling later. The ВКТ-7, the ТВ7 and the ТСРВ-026М keep such totals.
Confidence: high.

**The weather explains the winter, not the day.**
Source: the sample against daily temperatures of [Open-Meteo](https://open-meteo.com/) and, up to 19 March 2026, of the city's station as [Meteostat](https://bulk.meteostat.net/v2/daily/31960.csv.gz) publishes it.
What it says: over the heating season heat and temperature go together (correlation −0.79). From one day to the next they don't (0.02). That fits a supplier who sets the supply temperature for the whole town, and hot water that takes about 1 Gcal a day in every season. In summer the correction is absurd: at 20 °C outside it asks for no heat.
For us: the decree's point 118 and formula 6(2) of the housing rules are made for weeks without a meter. The [first research](metering-rules.md#a-meter-that-failed-or-whose-verification-expired) notes against D-16 that it ignores the weather. For single days that is a virtue.
Do: no weather in the estimate of days. If the weather is ever used, only for 15 days or more, and only on the part above summer's heat.
Confidence: high for this building; with the station's temperatures the picture is the same, the errors a little smaller. A building with its own regulator may follow the weather day by day.

**For a whole month the 12-month rule is usable as a check.**
Source: formula 6(2), [Rules 354, appendix 2](https://www.consultant.ru/document/cons_doc_LAW_114247/258ab675ee7f05bba9391a7b9b56a8816abf9758/). The formula itself is a picture there; we worked from the description of its parts, so it is our reading: heat of the past heating periods ÷ their degree days × those of the missing period, with 20 °C indoors.
What it says, for five periods estimated from the ones before:

| Period | Without taking off hot water | With hot water (0.97 Gcal a day) taken off |
| --- | --- | --- |
| `01.26` | +19 % (station +13 %) | +4 % (station 0 %) |
| `02.26` | +3 % (station −2 %) | −3 % (station −7 %) |
| `03.26` | −10 % | −9 % |
| `10.26 2` | −39 % | −16 % |
| `11.26` | +22 % | +26 % |

For us: with hot water taken off it hits within 10 % from January to March, and misses when heating starts. So it can show that a supplier's figure is roughly right, not that it is wrong by 5 %.
Do: **For the owner:** if we build it as a check of the supplier's figure ([proposed before](metering-rules.md#a-meter-that-failed-or-whose-verification-expired)), show it as a rough one, and not for October, November and April. It isn't needed for the first version.
Confidence: medium; the first periods have less than 12 months behind them.

**Where outdoor temperatures would come from.**
Source: the decree, point 117; the methodology, point 67; the sites below; a [forum thread of 2019](https://www.rosteplo.ru/forum/4/8520-temperatura-naruznogo-vozduha-v-otchetah-po-teplopotrebleniu/).

| From | For | Against |
| --- | --- | --- |
| the nearest state weather station, by certificate | the only source the rules name | costs money (forum); we found no price |
| the state archive of [ВНИИГМИ](http://meteo.ru/data/temperature-precipitation/) | official, daily, free | needs an account; we don't know how many weeks it lags |
| the meter's own sensor: the Эльф-03, ВКТ-7 and ТВ7 can archive one | free, on the building | not accepted for billing; many units have none |
| [Open-Meteo](https://open-meteo.com/en/terms) | every place, every day | free only for non-commercial use; 1.9 °C warmer than the station on average, up to 7.3 on a day |

For us: the 1.9 °C matter. At 15 missing days in the season up to March, the correction misses by 8.7 % with the station and is no better than a plain mean with the model over the full data.
Do: fetch nothing. If the 12-month check is built, let a person type the two mean temperatures from the certificate or the supplier's bill.
Confidence: high for the rules; the lag and the price weren't checked.

## Files of other meters

**Seven families lead the register.**
Source: the state register [«Аршин»](https://fgis.gost.ru/fundmetrology/cm/results/), verifications in 2025 by type name, counted on 30 December 2026. No serial number was looked up.

| Model | Verified in 2025 | Days in the archive |
| --- | --- | --- |
| ВКТ-7 (ВКТ-9: 6 900) | 37 800 | 128 |
| ТВ7 | 35 900 | 180 |
| ВЗЛЕТ ТСРВ | 33 100 | 186 for the ТСРВ-026 |
| КМ-5 | 27 900 | not checked |
| СПТ941 (СПТ944: 4 500) | 13 600 | 365 |
| ТЭМ-104 | 8 200 | not checked |
| Эльф and КАРАТ-307, one type | 5 400 | 128 for the Эльф |

For us: we ship the profile of the last one in this list. In Vladivostok the ВКТ-7 and the ТВ7 are the ones we [saw in use](people-and-alternatives.md#what-they-could-use-instead).
Do: ask the first customers for an export of the ВКТ-7 and the ТВ7 first (D-21 stays: a profile needs a real file).
Confidence: high for the counts, medium as a share of what is installed. They are for the whole country and all kinds of buildings, and we searched 28 names, so a model may be missing.

**What our device profiles couldn't read.**
Source: the three reports above; the manuals named above, of the ТВ7's program [Архиватор](https://termotronic.ru/upload/po-arkhivator-rukovodstvo-polzovatelya/), of [ПРОЛОГ](https://xn--80afpics.xn--p1ai/upload/iblock/b09/prolog_34_15_v3_15_0_man.pdf) for the СПТ, of the [ТСРВ-026](https://vzljot.ru/upload/iblock/541/4f6bs772ubp6p2cg1xkp0g4v0g0p6shb/re1_tsrv_026_doc2_9.pdf).

| What the file has | Where | Our profile today |
| --- | --- | --- |
| tonnes and no cubic metres | heating input of the ВКТ-7 reports; an Эльф set to mass | can't be published: volumes are required, and a mass was never read |
| two heat inputs, heating and hot water, one table each, with the same serial number and the same titles | ВКТ-7, ТВ7 | one file is one meter; the first title counts, so the second input is lost silently |
| one column of codes for each quantity | the ВКТ-7's text report | one status column |
| hours without counting (ВОС) beside hours worked (ВНР) | ВКТ-7, ТВ7 | ignored |
| `----` for a day without values | the ВКТ-7's text report | the line is refused; above half of the lines the whole file waits |
| columns drawn with <code>&#124;</code> | the ВКТ-7's text report | not among the separators |
| a title over two or three rows, the unit in a row of its own | all three reports | one header row; the unit row is refused as a day |
| columns that the user chose | Архиватор and ПРОЛОГ both work with templates | fine, titles are found by name; a missing one stops the file |
| PDF or an Access database | Архиватор gives Excel, PDF or Access | only the Excel one |
| running totals of mass | ТСРВ-026М | totals only for heat, volume and hours |
| another heat column | the Эльф: `Q1_под`, `Q1_обр` or `Q1`, by its scheme | a profile for each; possible |

For us: dates (`25/10/22`), decimal commas, units and a shifted day are covered. Mass and the second input aren't details: they are the normal case for the most common meter.
Do: read `supply_mass` and `return_mass` as quantities and accept either volume or mass. Where only the mass is there, print it as measured and leave the cubic metres empty, or compute them backwards with the density. Let a profile name a heat input, so that one file feeds two metering points. **For the owner:** D-19 defines the tonnes as our computation; a meter that measures them itself knows better.
Confidence: high for what the reports show. They are printouts, though: we haven't seen a real Excel export of any of these models.

**A meter that stood still would be estimated.**
Source: the November report; [Files](../spec/journal/month.md#reading-the-file).
What it says: 12 of its 29 days are `----` with 0 hours worked and 24 without counting. The 13th carries a broken sensor's −144.3 °C.
For us: we refuse a line without values and treat its day as missing, so D-16 repeats a normal day: heat for days on which the meter says it didn't work. The keeper is asked for no cause. With 15 such days of 29 the file would wait as `mostly_bad`, as if the profile were wrong.
Do: a line with 0 hours worked is a reading of 0 hours, whatever else is empty. It leads to the question for the cause (D-18). Don't count such lines as bad.
Confidence: high.

**The second pair of columns in our file is a water channel.**
Source: manual of the Эльф, 1.2.2, 1.3.2.2 and table 1.5.
What it says: letters such as `b`, `c`, `d` name channels that measure only a volume of water. The device counts hours worked separately for each channel. So `Vc` is the volume of a separate water meter, and the second hours and codes belong to it. On 26 October it shows 23.93 hours against 23.88 for the heat.
For us: this answers most of Q-15. Which water it is (cold, hot or make-up) isn't in the manual; at 0 to 0.1 m³ it is hardly used.
Do: ask the keeper what hangs on the second input. Go on leaving the columns out.
Confidence: high for the meaning, from a manual of 2009.

## Added while writing about other meters

Read on 31 December 2026, in the texts themselves.

### The balance is judged over the period

Source: [the methodology](https://files.stroyinf.ru/Data2/1/4293768/4293768408.htm), point 92.
What it says: M1 − M2 is formed "за отчетный период" and held against the errors of both flow meters. If more came back than those allow, the flow meters are checked and the heat of "этот период" is calculated.
For us: the proposal [above](#our-checks-tried-on-real-days) to ask about single days has no source, and it would ask on 50 of 373 days of the [ТВ-7's journal](../discovery/evidence.md#two-more-buildings). Over whole periods the sample lies between −0.45 and +0.10 %.
Do: ask once for the period, above 4 %; a single day is a note.
Confidence: high for the text. For the ТВ-7's building we haven't computed the periods, because its file isn't in the repository.

### What the program of the ТВ7 writes

Source: the maker's manuals of [Архиватор](https://termotronic.ru/upload/po-arkhivator-rukovodstvo-polzovatelya/), 5.1 to 5.6, and of the [ТВ7](https://storage.ua.prom.st/424882_tv7_rukovodstv__i_red.2.03.pdf), edition 2.03, tables 2 and 4, 2.8, 3.4.7.
What it says:
- Reports are `.xls` and PDF. Each input has its own file, named `…_ТВ7-№…_АС_…_ТВ1(2)`: `АС` is daily, `АЧ` hourly, `АМ` monthly. The user chooses the columns and their order for each input.
- `Qтв` is all the heat of the input, `Q12` that of pipes 1 and 2, `Qг` hot water. Heat is in Gcal or GJ, by a setting of the device.
- Codes of abnormal situations stand beside each value or not at all, by the template; a star always says that there was one.
- Volumes, masses, heat and hours exist as running totals at the end of each day, in an archive of their own of 180 days. They aren't among the columns the manual lists for the daily report.
- The cold water temperature is not used (0), a constant, or measured. Temperatures of a day are weighted by mass.
- With some settings the archive holds constants in place of a temperature or a volume, and equal masses in place of the measured ones. The volumes stay.

For us: XLS and one file for each input are the normal case for one of the two commonest meters. Whether its files bring running totals depends on what the service downloads.
Do: see [Meter models and journal forms](../spec/meters/models-and-forms.md). An untouched file is still needed: the manual shows no sheet as text.
Confidence: high for the manuals, medium that the service's website gives out the same files.

### Megawatt-hours

Source: the maker's manual of the [КАРАТ-Компакт](https://www.logika-consortium.ru/wp-content/uploads/2016/03/Rukovodstvo-po-ekspluatatsii-3.pdf), which shows MWh; our [evidence](../discovery/evidence.md#two-more-buildings).
What it says: MWh × 0.8598 = Gcal. That is 1 ÷ 1.163, rounded. The journal of the building read by hand uses 0.86, which is 0.02 % more: 71.15 Gcal would be 71.13.
For us: we found no rule that names a factor. The methodology allows Gcal, GJ and MWh and gives none.
Do: divide by 1.163, in the second supplier's form too ([D-60](../discovery/decisions.md)).
Confidence: high for the arithmetic, low that no supplier prescribes a factor.

## Assumed so far without a source

- Heat is supply mass × (t1 − t2). True for closed systems only.
- Volumes are in every file, and a mass is our own computation.
- One file is one meter with one heat input.
- "Hours worked" means the same in every meter. It depends on the settings.
- A return above supply is a doubtful day. By the methodology it can cost the period.
- 5 % and 0.05 Gcal, 2 % and 1 m³: our choices, not from a rule. They are quiet; the first can be tighter.
- An estimate should follow the weather. For single days it shouldn't.
- A day without values is a missing day. It may be a meter that stood still.

## Looked for and not found

- A published standard for validating daily **heat** readings. The European and Russian texts limit the error of the device, not of the day's value.
- The ways other countries estimate electricity (Norway's Elhub, Ontario); the search gave no text, and California sufficed.
- A real Excel or CSV export of a ВКТ-7, ТВ7, СПТ941 or ТСРВ. The page with a picture of the СПТ941's export answered with another page.
- What the Эльф counts while the flow is too low. Our file can't tell: the days that lost minutes lie within the usual scatter.
- The limits set in the sample's meter, such as its minimum flow.
- A forum thread that is said to show an Эльф-04 with 24 hours on contract values; it no longer opens.

## Questions only people can answer

**The owner**
1. Do open systems and hot water inputs belong in the first version?
2. May a mass that the meter measured be printed as it is (D-19)?
3. Does a gap in the middle take the mean of both neighbours (D-16)?
4. Is a day with 0 hours and no values a day that needs a cause, and never an estimate (D-16, D-18)?

**The first customer**
1. Which of the buildings are open, which closed, and which have a second input for hot water?
2. One file, as exported, from every model, above all the ВКТ-7 and the ТВ7, and the printout of one meter's settings.
3. What hangs on the second input of the Эльф-03?

**The supplier**, in writing
1. From which difference between the pipes do you reject a month?
2. Whose outdoor temperature do you use when you calculate?
