# Buildings and meters

Summary: what is kept about a building, its meter and its supplier after the first day: correcting what was typed, verification dates, contract data, old journals, archiving and bringing back.
Read this when: you build the page of a building, or change anything about a building, a metering point, a meter or a supplier.
Status: waiting for Q-03, Q-08, Q-24

## Purpose

**The problem.** Things are typed wrongly, change, and run out. In Excel nobody notices that a sensor's verification has expired, although [the whole meter then counts as failed](../../research/metering-rules.md#a-meter-that-failed-or-whose-verification-expired).

**Whose job.** The keeper's, a few times a year: a new telephone number, a slip found in a serial number, a sensor that goes to verification, a building that leaves. It is done when the next journal is right and no earlier one has changed.

Adding a building and its first readings is in [The first day](first-day.md), another meter in [The days of a period](../journal/period-days.md#a-meter-that-is-replaced-or-reset).

## Out of scope

| What | Where it comes |
| --- | --- |
| Who may do what | [Access](access.md#who-may-do-what) |
| Room in the subscription, buildings it has locked | [The subscription](subscription.md#fewer-buildings-from-the-next-term-on) |
| Acts of admission and of the yearly check, seals | nowhere yet: no decision asks for them. [The research](../../research/metering-rules.md#what-else-the-keeper-answers-for) does |

## The place and the device

A **metering point** is the place where heat enters a building; it stays. A **meter** is the device there with one unbroken chain of running totals. A new device, or the same one that starts its totals again, is a new chain with its own opening readings (D-35). So the sample's Эльф-03 no. 19503113 has two: one until March 2026, one from May (E-07). Readings belong to the point and name the device; a day belongs to one device at most.

A building can have several points, "Ввод 1" and "Ввод 2", each with its own periods and journals.

| | Rule | A change |
| --- | --- | --- |
| Address | 1 to 300 characters. Unique in the organisation, archived buildings included; case and repeated spaces don't count | counts for journals made afterwards |
| Name of building or point | for the staff, never printed; a point's is unique in its building | at once |
| Closing day | [The days of a period](../journal/period-days.md#the-days-a-period-has) | from the period after the running one |
| Due day | 1 to 31, the day the supplier wants the journal (D-17, a default until Q-03 is answered) | [the reminders](../journal/notifications.md#the-reminder-before-the-date) follow |
| Serial number | 1 to 40 characters, spaces around it removed, case doesn't count, leading zeros do | [below](#correcting-what-was-typed) |
| Model | one that has a profile, or typed, 1 to 60 characters; then its files wait for one | the same |
| What it measures | [closed, open, hot water, or nobody knows](../meters/kinds-of-metering.md#what-the-meter-measures); read by hand or not | open periods; closed ones may need correcting |

`BLDG-01` **One number, one device.** A second meter in use with the same number and model must be refused, and the page names the building that has it. In use means that it has no last day and its point isn't archived. Two exceptions (our choice):

- the second [input of the same device](../meters/models-and-forms.md#a-meter-with-two-inputs);
- **the same number on another model**, after a question. Makers number for themselves: in the state register one ending of five digits [stands on 456 devices](../../research/metering-rules.md#looking-a-device-up-in-the-register) of a single year. A file then goes to the one whose model can read it; if both can, it waits and asks.

## Correcting what was typed

A correction must always have a reason, and it is recorded.

| What | When | What follows |
| --- | --- | --- |
| Model | at any time | waiting files are read; journals that exist keep the old one |
| Serial number | at any time | the same, and [see below](#a-wrong-serial-number) |
| Opening readings | at any time | open periods change. A closed one [needs a corrected journal](../journal/corrections.md#readings-that-arrive-after-sending), and so does every later one, because its totals move (D-25) |
| Opening day | while the first period is open | [all periods are made anew](../journal/period-days.md#the-days-a-period-has). If it moves back, the days that weren't taken before are taken from the files we have, without another upload. Once the first period is closed, the point is [archived](#archiving-and-bringing-back) and added anew, and its files are [read again](../meters/models-and-forms.md#which-profile-and-which-meter) (our choice) |

### A wrong serial number

If files were read under the wrong number, **another device measured what they brought**. So the correction and the removal must be one step: all these days lose their file's reading, and the files go to the meter that has their number, or wait for it. Typed days stay, because a person meant this place. Closed periods that showed the other building's heat need correcting.

Before that the page must say how many days will go and which journals follow. A number that differs only in case is the same number, and nothing goes.

`BLDG-30` **Two numbers that were exchanged must be corrected in one step** (our choice). Each is in use at the other building, so `BLDG-01` would refuse whichever comes first. The page offers it where it names that building, and says what follows for both.

## Verification

D-46. A single sensor whose verification (поверка) has run out [makes the whole meter count as failed](../../research/metering-rules.md#a-meter-that-failed-or-whose-verification-expired), and the supplier may bill by the norm, however good the readings are. Nobody notices it in Excel.

- `BLDG-02` **Kept for each device of a point**: the heat calculator, which is the meter itself, flow meters, temperature sensors (often a pair with one paper), pressure sensors. Kind, place, type, serial number, when it was verified, and the last day on which that is valid. A device with two inputs has one date for both.
- `BLDG-03` **It must never be demanded.** Without a date the building's page says "дата поверки не указана", and nothing warns.
- `BLDG-04` **Told 90 and 30 days before**, in [the mail of the morning](../journal/notifications.md#messages-and-the-mail-of-the-morning). A date that is nearer than that when it is typed, or past, comes in the next one.
- `BLDG-05` **The last valid day must still count.** From the day after, the period names the device and its days, on its page and [before closing](../journal/month.md#what-keeps-a-period-open). It may be closed, no reading is thrown away and no figure changes.
- `BLDG-06` **A later verification must end the warning, not the gap.** Days between two verifications stay named with their period. If the device passed, that [speaks for the readings in between](../../research/metering-rules.md#a-meter-that-failed-or-whose-verification-expired), and the page says so, because the keeper can ask for a recalculation.
- `BLDG-07` **It must not be printed** (our choice). The supplier decides whether a meter counts, and the paper says how figures were made.
- `BLDG-08` A device that was changed gets an entry of its own; the old one stays with its last day.

<!-- BEGIN GENERATED: verification -->
| Verified | Warned on | Days without, in the period 24.10 to 23.11.2026 |
| --- | --- | --- |
| 11.11.2022 to 10.11.2026 | 12.08.2026, 11.10.2026 | 11.11 to 23.11.2026, 13 days |
| 11.11.2022 to 10.11.2026; 20.11.2026 to 19.11.2030 | 12.08.2026, 11.10.2026, 21.08.2030, 20.10.2030 | 11.11 to 19.11.2026, 9 days |
| 11.11.2022 to 10.11.2026; 30.10.2026 to 29.10.2030 | 12.08.2026, 11.10.2026, 31.07.2030, 29.09.2030 | none |
| not entered | never | none |
<!-- END GENERATED -->

All made up.

### Looking it up

The state register «Аршин» answers a program [without a key](../../research/metering-rules.md#looking-a-device-up-in-the-register).

- `BLDG-09` **It may be asked only for an organisation whose administrator has agreed** (D-46). What leaves us is a number and a type, sent by our server: no name, address or company. The page says that before it asks for the agreement, which can be taken back.
- `BLDG-10` **A person must pick the device once.** The register is searched by number and type, and shows type, number and date of what it found. If nothing fits, the date is typed.
- `BLDG-11` After that a newer verification of this very device is taken over by itself, recorded as "платформа". One that found the device unfit must be told at once and changes nothing.
- `BLDG-12` A typed date must never be overwritten: if the register says otherwise, both stand there until a keeper chooses.
- `BLDG-13` If the register doesn't answer, nothing may wait for it, and nothing says that a verification is missing.
- `BLDG-31` **One question at a time, for all customers together** (our choice): it is an office's server, and third parties speak of a limit. The number is looked for as a part of what stands there, over the last six years: laboratories write `№ 104418`, and [the bare number finds nothing](../../research/metering-rules.md#looking-a-device-up-in-the-register).

## Supplier and contract data

- `BLDG-14` **A supplier** is a name and one of the published [forms](../meters/models-and-forms.md#a-second-form); it serves any number of buildings. One that is archived can't be chosen any more and stays where it is. A building without one gets the standard form.
- `BLDG-15` **The form must be chosen by its look**: each stands there as a filled page. Whoever doesn't find theirs is told what to send us, an empty form without anybody's name or data, and to which address. Until it is there, the standard form serves.
- `BLDG-16` **Contract data and device settings** are what the form asks for, texts of up to 200 characters. Number and model of the meter come from the meter.

| Where on the sample's form | What | Belongs to |
| --- | --- | --- |
| rows 1 and 3 | contract number, identifier, responsible person, telephone | building |
| row 6 | Gо1, Gо2; Gн1 to Gн3; Gв1 to Gв3; С1 to С3; tхк, ПЛ, СП, КД1, КД2, ЧР, ТС, AQ | metering point |

- `BLDG-17` **What is empty must be said and stops nothing** (D-20, a default until a supplier answers Q-08): in the sample all of it is. The form names what is worth a warning; for the sample's that is the contract number, the identifier and the responsible person. Of these the number matters most: a supplier in Komi [doesn't process a report without it](../../research/people-and-alternatives.md#how-suppliers-take-the-reports).
- `BLDG-18` **A change must count for journals made afterwards** and never ask for a corrected one, because no figure changed. A keeper can [have a returned journal made again](../journal/month.md#the-journal-and-its-marks).
- `BLDG-19` After a meter was replaced the settings stay, and the page asks to look at them until somebody has saved them.
- `BLDG-20` The responsible person is somebody of the company, whose name we keep [on its instruction](../../research/accounts-and-law.md#the-company-is-the-operator-we-act-for-it) (D-53). It is printed and shown to members, and nowhere else.

## Old journals

D-30. Files from before the platform are kept with their building, byte for byte, with a note such as the month. Nothing is read out of them. Any kind of file up to 20 MB, 5 GB for an organisation, the same file once (our choice). One that was uploaded by mistake can be hidden, with a reason; it is deleted only with the organisation's data (D-24).

## Archiving and bringing back

An administrator archives a building, a keeper a point, at any time, also after the subscription lapsed (D-38).

- `BLDG-21` **First the page must say what is left undone**, because afterwards nobody is reminded of it: journals not handed in, a returned one, a correction, and estimated days that no next journal will settle (D-41, a default until Q-24 is answered). In October 2026 that would be 5.50 of 48.00 Gcal. One may archive all the same.
- `BLDG-22` **It must stop counting at once** (D-23), and leave the month, the list and the mails. Everything in it can still be read and downloaded.
- `BLDG-23` Nothing in it may be changed, and no new period begins. A file for its meter waits.
- `BLDG-24` The meter's number is free. A device that moves to another building is archived here and added there, with new opening readings.
- `BLDG-25` **Bringing it back** needs room in the subscription for all of it, and the number must still be free. Otherwise nothing comes back, and the page says why. The periods up to today are there, and the waiting files are read.
- `BLDG-26` After a long pause that is a row of empty months. [Recording the meter anew](../journal/period-days.md#a-meter-that-is-replaced-or-reset) makes the pause a gap, and the page offers it.

A building that goes to another company isn't archived but [handed over](access.md#handing-over-a-building).

## Must never happen

- `BLDG-27` A day keeps the reading of another building's device after the number was corrected, or loses it while the new number isn't there yet.
- `BLDG-28` A journal that exists says another address, number or person than on the day it was made (I-02).
- `BLDG-29` An organisation's serial numbers go to the register without its agreement, or together with its name.

## Pages

Where a picture differs, this text counts.

| Job | Must be visible | Pictures |
| --- | --- | --- |
| Find a building, and see which lacks something | address, number, supplier, due day, what is missing; archived ones on request | [list](../../design/screens/buildings/buildings.png), [phone](../../design/screens/buildings/buildings-phone.png) |
| Know a building | what is missing first; each point with its meters and gaps in time; verification; contract data; periods with their journals; old journals; [history](access.md#the-record-of-changes) | [building](../../design/screens/buildings/building.png), [phone](../../design/screens/buildings/building-phone.png); [contract data](../../design/screens/buildings/contract-dialog.png) |
| Correct a slip | what follows, before it is saved | [number](../../design/screens/buildings/correct-number.png), [reading](../../design/screens/buildings/correct-opening.png), [day](../../design/screens/buildings/correct-day.png) |
| Keep verifications | what stays without one | [new date](../../design/screens/buildings/verification-dialog.png); the register: [before](../../design/screens/buildings/register-consent.png), [found](../../design/screens/buildings/register-found.png); [the period](../../design/screens/buildings/period-expired.png) |
| Archive | what is left undone | [dialog](../../design/screens/buildings/archive-dialog.png), [bringing back](../../design/screens/buildings/restore-dialog.png) |
| Suppliers | form, number of buildings | [suppliers](../../design/screens/organisation/org-suppliers.png), [choosing a form](../../design/screens/organisation/supplier-dialog.png) |

## Good when

| What a person can tell us | Until then, a session checks |
| --- | --- |
| Nobody's meter runs out of verification unseen | the clock goes over each row of the table above: mails, the period's page, the question before closing |
| "Is this meter still valid?" is answered from the building's page | a calculator and four sensors, one of them out of date: it is named, with its days |
| A slip in a serial number costs a minute and leaves nothing behind | two meters with their numbers exchanged, October closed for one: correct both; each has its own days, one closed period needs correcting |
| A new telephone number is on the next journal and on no earlier one | change it, make a journal, compare the files from before byte for byte |
| Whoever archives a building isn't called by the supplier a month later | archive one with a journal not handed in and two estimated days; bring it back after three months |

Tests ask a [stand-in](../operations/installation.md#stand-ins) of the register, never the register itself.

## Build order

| Part | One sees | Must match |
| --- | --- | --- |
| 5. Correcting | number, model, readings and opening day of the sample, with October open and closed | `october.json` after each way back |
| 6. Supplier, contract data, old journals | rows 1, 3 and 6 filled; a file comes back byte for byte | |
| 7. Archiving | away and back | |
| 8. Verification | typed dates, warnings, then the register | `verification` in `first_day.json` |

Parts 1 to 4 stand in [The first day](first-day.md#build-order).

## Open questions

- Whether the supplier wants an expired verification named on the paper.
- How the register writes the numbers of the customers' meters. We looked up none, because they are the customers'.
