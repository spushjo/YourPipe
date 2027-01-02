# Meter models and journal forms

Summary: a second meter model or a second journal form without a release: device profiles, XLS and XLSX, a meter with two inputs, journal templates.
Read this when: you build or judge device profiles, the reading of files, metering points of one device, or journal templates.
Status: waiting for Q-39

## Purpose

**The problem.** Every meter model writes its own file, and a second supplier has another form. If each needed a developer, the next building would wait for a release.

**Whose job.** Two people's. The keeper wants a building with another meter to be as little work as any other. A platform administrator wants to set up a model or a form in an afternoon, without a developer and without a wrong number for everybody at once.

[A month](../journal/month.md) holds here too. How such meters are counted is in [Kinds of metering](kinds-of-metering.md).

**One rule runs through all of it: no part of the program may ask for a model.** What a meter's file looks like stands in a device profile, what it measures at the metering point, what the paper looks like in a journal template ([ADR-0004](../../adr/0004-configuration-and-drivers.md), D-03, D-12). A protocol nobody has implemented still needs a driver (D-04).

## Out of scope

| What | Where it comes |
| --- | --- |
| Open systems, hot water, recorded masses, running totals, readings by hand | [Kinds of metering](kinds-of-metering.md) |
| Many files at once, reminders to read a meter | [Many buildings](../journal/many-buildings.md), [Messages and reminders](../journal/notifications.md) |
| Adding a meter; verification dates (D-46), contract data | [The first day](../customers/first-day.md); [Buildings and meters](../customers/buildings-and-meters.md) |
| Hourly archives | [not in the first version](../overview.md#what-it-leaves-out); such a file waits and says so |

## An unknown meter model

- `MODEL-01` The keeper uploads its file. No profile reads it, so it must wait, say so, and nothing of it is lost.
- `MODEL-02` **The keeper may hand this one file to us** with a button that says what we get: a serial number and one building's consumption. It opens nothing else of the organisation ([support](../customers/access.md#support-access)), and it is recorded (our choice).
- `MODEL-03` A platform administrator describes it in a profile, tries that on the file, and publishes it.
- `MODEL-04` Whoever handed the file over must be told and led to the waiting files, and can have them read again with one action. A person does it, because a profile serves everybody and the platform doesn't touch one organisation's files because of another's.

Samples are seen by platform administrators only and deleted 30 days after upload (our choice).

## What a profile has to be able to say

It describes and never computes: a profile with formulas would be a program without tests. Each row is there because a real file or a maker's manual [has it](../../research/readings-quality.md#files-of-other-meters):

| About | It says |
| --- | --- |
| the file | CSV, XLS or XLSX; where the device's number stands, by the text around it; which rows below the days are no days |
| each input | what introduces its table or which columns are its own; one pipe or two |
| each column | its title, its quantity, its unit |
| a quantity | `heat`; volume and mass of supply and return; both temperatures and that of the cold water; hours worked; the running total of each that adds up |
| status codes | one column or one beside each value; how they are separated; the Russian text of each; which mean "nothing", and which that the meter [used a constant](kinds-of-metering.md#substituted-values) |
| signs | for "no value", such as `----`; the decimal sign and the order of the date, if the file can't show them |
| the archive | how many days the device keeps, so that the page can say until when a missing day can still be read |

- `MODEL-05` **It may be published only with** the day, heat, hours worked, and for each pipe a temperature and either volume or mass. Without hours nobody could tell a day without heat from a day without a meter.
- `MODEL-06` **`heat` must be all the heat of the input.** The ТВ7 has `Qтв` for that, beside `Q12` for the heating pipes alone and `Qг` for hot water. The wrong one loses the hot water, and no check sees it in an open system.
- `MODEL-07` **The unit in the file must count before the profile.** The same ТВ7 writes Gcal or GJ, by a setting. If the file names another unit than the profile, it waits for a second profile of the model; it must never be converted on a guess.
- `MODEL-08` GJ ÷ 4.1868, MWh ÷ 1.163 (D-60: for every form, also where the old journals used × 0.86), litres ÷ 1 000, minutes ÷ 60, then rounded to 6 decimals.
- `MODEL-09` Two models must not share a name, nor another name people type for them. A model may have several profiles, because several programs read it out.

### Files as programs write them

The content decides what a file is, not its name. **What is taken must be the stored value, not what Excel shows**: a cell may show 2.9 and hold 2.876. A library that gives the shown one is no good, and none may turn a cell it can't read into 0. For XLS we tried two, and both fail: `pbnjay/grate` gives 0 for 2.88, `extrame/xls` 0.10.0 gives 2.9 for 2.876. `b0r1ssh/go-xls` 1.3.0 promises stored values and is untried. XLS can't be left out: it is what the program of the ТВ7 writes.

### Trying and publishing

- `MODEL-10` **Trying** must read the sample with the code of the real import and store no reading. It shows device, inputs, days, values in our units beside the cells they came from, refused lines, what the [checks](../numbers.md#checks) say, and which other profile reads the same file.
- `MODEL-11` **Publishing** must have a good trial of exactly this version, with at least one day. If another published profile of the same model reads the file with other results, it is refused.
- `MODEL-12` Exchanged volumes set off a check on [14 of 338 days](../numbers.md#checks) only. So the administrator must confirm the titles of supply and return one by one, against a report of the device.
- `MODEL-13` **A published version must never change.** The next one replaces it for new files. What was read stays and names the version that read it. If the old one was wrong, we see how many organisations used it, without names, and their keepers read their files again.
- `MODEL-14` A withdrawn version must not bring back the one before: files wait.
- `MODEL-22` **The profiles of the Эльф-03 and the ТВ-7 (D-21) and both forms (D-12) come with the program**, as data like any other, so a new installation has them from its first start. A release must never replace a version that a person published (our choice).

### Which profile and which meter

The device's number inside the file finds the meter among those of the organisation: the one in use, otherwise the one that ended last. [Two models can have the same number](../customers/buildings-and-meters.md#the-place-and-the-device); then it is the one whose model can read the file. Of the profiles that can read the file, that of the meter's model counts. If the model is another one, the file waits, names both, and offers to correct it.

`MODEL-15` **Reading a file again** is open to a keeper at any time. The result takes the place of all this file said before, also where it now says nothing. The moment of upload stays the first one, so an old file never wins over a newer one (D-31). In a closed period that is [a change like any other](../journal/corrections.md#readings-that-arrive-after-sending). If it can't be read any more, what it brought stays.

A waiting file is read by itself when what it waited for is there: the meter, its number or model corrected, its building restored or unlocked.

## A meter with two inputs

Heating and hot water often go through one heat calculator, each with its own pipes and hours (D-45). **Each input is a metering point of its own**, with its periods and its journal, and both name the same device.

- `MODEL-16` A file with both inputs must feed both points, or neither (I-12). If one has no point here, the file says so and the other is read.
- `MODEL-17` The ТВ7's program writes a file for each input, and we have seen only its name say which. The name may decide this one thing, never the meter. If nothing tells, the keeper chooses. **If most days of such a file contradict what the point has already, it must wait** and asks whether it is the other input: otherwise hot water would replace the heating of a whole month (our choice).

## A second form

A template is an Excel workbook with placeholders in its cells, and a short definition. Whoever knows the supplier's form prepares it in Excel. What [the paper owes its reader](../journal/printed-journal.md) holds for every form: each day nobody read is explained, empty instead of 0, the second sheet, no leftovers of another workbook (E-09). The second form, [cell by cell](../journal/printed-journal.md#the-second-suppliers-form), is the one of D-62.

| A template has to be able to place | Because |
| --- | --- |
| every figure of the [sample's form](../journal/printed-journal.md#the-form), for the period and for each day | it is the first template |
| the running totals at the end of **each day**, in MWh beside Gcal. The two have [their own opening readings](kinds-of-metering.md#a-meter-read-by-hand), so neither total is the other ÷ 1.163 | the second supplier's form has them (D-60) |
| contract data it names itself, each with a Russian label, and whether a missing one brings a warning | every contract asks for others (D-20) |
| for the marks, the settlement and whatever is added to the measured heat: its place on the page, or that it stands on the second sheet only; and the line that points there | the second supplier's form has no place for them (D-62) |
| its own words for the marks, and how many days it has room for | the sample's has 34 |

- `MODEL-18` **The way of estimating belongs to the form** (D-16): the mean of the last three full days, or the last full days repeated in their order, as many as are missing. 22 and 23 October would be the 20th and 21st again. If fewer full days are in reach than are missing, they begin again with the first (our choice). A gap with full days on both sides stays with [D-43](../numbers.md#days-without-readings). Another form or way counts for open periods only.
- `MODEL-19` An unknown placeholder must be refused with its cell, when the workbook is uploaded, and so must a form with room for fewer than 34 days, [the longest period](../journal/period-days.md#the-days-a-period-has): otherwise a day could be missing on the paper (our choice).
- `MODEL-20` **It must be tried on made-up journals that come with the platform; nobody's data is opened.** Between them they have each mark, a settlement, a corrected journal, both kinds of supplier's figure and a full month. Publishing needs a trial of exactly this version.
- `MODEL-21` A published version must never change; the next replaces it. A withdrawn one goes on for suppliers who have it and can't be chosen any more. A sent journal is never made again from another version (I-02).

## Fetching readings from meters

Not built before launch (D-11), but settled now, so that it fits in one place. A driver hands over what a person would upload: bytes, a name, the moment, and the connection in place of the person. From there on it is a file like any other, with the same profile, checks and origins. A driver must never touch readings or periods.

## Pages

Where a picture differs, this text counts.

| Job | Must be visible | Pictures |
| --- | --- | --- |
| Describe a file | the sample beside the fields; what is still missing for publishing | [fields](../../design/screens/platform/device-profile.png), [tried](../../design/screens/platform/device-profile-tried.png), [models](../../design/screens/platform/devices.png) |
| Hand a file over; add the second input | what we get and what not; what the file has of each input | [nobody reads it](../../design/screens/files/import-unknown.png), [two inputs](../../design/screens/files/import-inputs.png) |
| Set up a form | the cell of each mistake; the trial journals as PDF and Excel | [forms](../../design/screens/platform/forms.png), [a mistake](../../design/screens/platform/form-edit.png), [tried](../../design/screens/platform/form-tried.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| A platform administrator sets up a model within an hour from a file they have never seen | `export_second_model.csv` goes in, waits, gets its profile in the interface, and gives `second_model.json`; no program was changed |
| The keeper of 50 buildings doesn't notice which meter a building has | the same steps and words from file to journal for both models |

`export_second_model.csv` is made up: two inputs, GJ, recorded masses, totals, two lines missing, `----` for a day without work.

<!-- BEGIN GENERATED: second-model -->
| Input 1, October 2026 | Heat, Gcal | Supply, m³ | Supply, t | Hours | The day |
| --- | --- | --- | --- | --- | --- |
| 10.10 | 2.85 | 303.40 | 296.55 | 24 |  |
| 11.10 | 2.73 | 294.60 | 287.92 | 24 |  |
| 12.10 | 2.56 | 298.65 | 291.38 | 24 | spread |
| 13.10 | 2.56 | 298.65 | 291.37 | 24 | spread |
| 14.10 | 2.47 | 297.10 | 289.77 | 24 |  |
| 15.10 | 0.00 | 0.00 | 0.00 | 0 | stood still |
| 16.10 | 2.31 | 292.40 | 285.34 | 24 | used a constant for a sensor |
<!-- END GENERATED -->

## Build order

Parts 4 to 6 stand in [Kinds of metering](kinds-of-metering.md#build-order).

| Part | One sees | Must match |
| --- | --- | --- |
| 1. Profiles | the second model goes in without a release | `second_model.json` |
| 2. XLS and XLSX | the sample's days from both, a value shown rounded, a damaged file, one with a password | `readings_export.json` |
| 3. Two inputs | two journals of one device | `form_second_model.json`, `form_hot_water.json` |
| 7. Forms | the second supplier's form printed; the other way of estimating | `second_form_*.json`, `form_october_repeated.json` |

## Open questions

- What an untouched export of the ТВ-7 looks like. D-21 promises its profile, and we have only a copy pasted into a journal.
- Which other models the 100 buildings have (Q-39).
