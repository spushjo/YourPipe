# Metering

Summary: metering points and meters, opening readings, replacing or resetting a device, which value of a day counts and how a change is traced, what a person may type, and the checks on readings.
Read this when: you build in the module `metering`, accept or read readings, add or change a check, or need to know why a day has the value it has.

Fields are in [data-model.md](data-model.md#entities-of-metering). How a file becomes readings is in [ingestion.md](ingestion.md). What a missing day or lost hours do to a period is in [periods.md](periods.md). A rule without a source is my own choice.

## Adding a meter

A keeper adds the metering point and its first meter together, in one request. A building may have several points; each has its own periods and journals.

| Asked | Rule |
| --- | --- |
| Name of the point | proposed "Ввод 1", "Ввод 2"; unique in the building |
| Resource | heat. Water and electricity can be stored and totalled (D-13) and are not offered in the interface |
| Serial number | 1 to 40 characters, spaces around it removed; compared without regard to the case of letters; leading zeros count. If a meter in use of the same organisation has it, the answer is `metering.serial_taken` with the building's address |
| Model | from the list of `ingestion`, or typed (1 to 60 characters). A typed one is no error: its files wait until a profile exists |
| Opening day | the date of the opening readings, not after today and not before 1 January 2000. The first period starts the day after (D-35) |
| Opening readings | heat in Gcal, supply and return volume in m³, hours worked: what the meter had counted by the end of that day. All four are needed, 0 is allowed |
| Where they were read | free text, such as "журнал за сентябрь" or "табло прибора" |

If the last journal by hand has cubic metres under the heading of tonnes, as the sample does (E-06), that figure is typed as volume. The mass is not asked: the tonnes start at 0 (D-19). The page says so beside the field, and that the date is the last day of the old journal.

**Example.** The sample moves to the platform after `10.26`, the sheet that ends on 5 October 2026. Opening day 5 October, heat 146.22, supply volume 30 087.5, return volume 30 079.62, hours 3 170. The first period begins on 6 October.

### Correcting what was typed

- Serial number and model can be corrected at any time, with a reason. Files that waited for the new number are taken up. Journals that exist keep the old one.
- Opening readings can be corrected at any time, with a reason. In a closed period this changes printed numbers and leads to a correction (D-25). The event is `metering.meter_changed.v1`.
- The opening day can be corrected only by `periods`, because it moves the edge of a period: as long as the meter's first period is open.

## Replacing or resetting a meter

D-35. The keeper names what happened: another device, or the same one whose totals began again, as in spring 2026 (E-07).

| Asked | Rule |
| --- | --- |
| Last day of the old meter | the last whole day it measured; not before its opening day |
| Opening day of the new one | the date of its opening readings: not before that last day, not after today |
| Opening readings, and where they were read | as for a first meter |
| Serial number and model | only for another device |
| Reason | 1 to 500 characters |

- The new row starts a new chain: the closing reading of the old one is not carried over, and **the tonnes start at 0 again**, like every first journal of a chain. A total that goes on over a reset would match nothing on the device.
- The days after the last day of the old and up to the opening day of the new meter are a **gap**: visible, without a journal, never estimated. If both dates are the same, there is none. A device that was changed at noon has no whole day then, so that day is a gap.
- A stored reading counts only on a day that lies between the opening day and the last day of a meter with the same device (`device_id`). So after a replacement nothing of the old device counts any more after its last day. After a reset the readings after the new opening day count for the new meter, because the device is the same. Files that waited for the new serial number are taken up.
- No unit of the subscription is claimed or released.
- The request goes to `periods`, which refuses it when closed periods stand in the way ([rule](periods.md#a-meter-that-is-replaced-or-reset)) and then calls `metering.replace_meter`. `metering` alone could not know.

**Example.** Reset: last day 23 March 2026, opening day 25 May 2026, heat 17.551, supply volume 525.491, reason "после ремонта". The 63 days from 24 March to 25 May are a gap, and the next period starts on 26 May.

A point that is no longer used is archived by a keeper: it leaves the overview, releases its unit, and can be restored like a building.

## Which value counts

Every value a day ever had is kept as a revision (`reading`). One of them counts. It follows from the rows; no field says it, so nothing has to be kept in step.

> Of the revisions of a day that are not `offered`, the one with the latest `counts_from` counts; if two are equal, the higher revision.

`counts_from` is the moment the **file was uploaded**, or the moment a person typed or chose. So a file that waited for a week does not win over one uploaded in between (D-31: between two files the later upload counts).

When a new value for a day arrives:

| The day has | The new value | Then |
| --- | --- | --- |
| nothing | from a file or a person | it counts |
| a value of a file | the same, from a file uploaded later | it is stored and counts, so that a file uploaded in between can't win later. The import counts it as "the same", and no event goes out |
| a value of a file | the same, from a file uploaded earlier, or from this import again | nothing |
| a value of a file | another, from a file uploaded later | it counts; the old one stays visible |
| a value of a file | another, from a file uploaded earlier | it is stored and doesn't count |
| any value | typed by a person, with a reason | it counts |
| a value typed by a person | the same, from a file | the file's counts: the day is no longer marked as entered by hand |
| a value typed by a person | from a file, and equal to a value of this day that a person replaced or rejected before | nothing: they have decided it already |
| a value typed by a person | any other, from a file | it is **offered**: the typed one goes on counting, the keeper chooses, and until then the period can't be closed (D-31) |

- "The same" means equal in every quantity and in the status codes. `24` and `24.00` are equal.
- Choosing stores a new revision that repeats the chosen values, with `chosen_from`. If the file's value is chosen, the row carries the file's import and line, and the day is a file's reading.
- An offer is undecided while the day has no higher revision that is not an offer. A second offer for the same day replaces the first.
- A choice that is open on a day of a **closed** period does not reopen anything, because the counting value has not changed. It stops the next period from being closed, like a correction, so that a doubt about a sent number is not carried on.
- Every change publishes `metering.readings_accepted.v1` with the point and the first and last day concerned.

**Example.** 22 October 2026 has no reading when the journal is made. The file of November brings 2.78 Gcal and 271.9 m³ as revision 1. Suppose the keeper had typed 2.80 Gcal on 24 October. Then the file's 2.78 is offered. They choose the file: revision 3 has the file's values, its import and line 5.

### Typing a day

A keeper types a day that is missing or corrects one that is wrong (D-31): heat, supply and return volume, both temperatures and hours worked, all of them, and a reason of 1 to 500 characters. When they correct, the fields hold the values that count now.

- The day lies between the meter's opening day and its last day, and is not after today.
- The limits below that refuse a line refuse a typed day too.
- A typed day is a real reading, not an estimate: it counts in means, may be repeated by an estimate, and is marked on the journal as entered by hand. Somebody read a display or a printout and says so. This is my choice; to guess a day, there is the estimate.
- What was typed can be taken back, with a reason. The day returns to the newest value of a file, or to having none. A file's value can be replaced by a typed one and not simply removed.

## Checks on readings

A check compares a day with physics, with the day before, or with its neighbours. It is computed from the values that count whenever days are read, and stored nowhere. The severity says what it stops:

- **refuse**: the line is not taken. The day has no reading, and the import shows the line with its reason.
- **ask**: the value is taken and shown as suspicious. A keeper confirms it with a note or types the right one. Until then the period can't be closed: `periods.unanswered_checks`.
- **note**: shown at the day, stops nothing.

| Code | Severity | Fires when | Why this limit |
| --- | --- | --- | --- |
| `hours_range` | refuse | hours worked below 0 or above 24 | a day has no more |
| `negative` | refuse | heat or a volume is below 0 | the form has no place for it, and a sum would hide it |
| `temperature_range` | refuse | a temperature below 0 or above 150 °C | the density formula holds for 0 to 150 °C; the sample has 18.30 to 105.41 |
| `future_day` | refuse | the day is after the day the file was uploaded | the meter's clock, or the order of day and month, is wrong |
| `heat_mismatch` | ask | the heat differs from supply volume × density × (t1 − t2) ÷ 1000 by more than 0.05 Gcal **and** more than 5 % | see the figures below |
| `return_above_supply` | ask | the return volume is above the supply volume by more than 2 % and more than 1 m³ | in the sample it is above on 51 days, by 0.97 % at most |
| `heat_without_hours` | ask | hours worked are 0 and heat or a volume is above 0 | the two contradict each other |
| `total_restarted` | ask | a running total is lower than on the day before | the device was reset or changed: the answer is usually to [record it](#replacing-or-resetting-a-meter) |
| `repeated_day` | ask | heat, both volumes and both temperatures equal those of another of the 31 days before, and the heat is above 0 | the sample's 19 copied days all do (E-01), its 313 real days and the meter's own file never |
| `supply_above_return` | note | the supply volume is above the return volume by more than 5 % | a leak, or water taken from the network; 3.05 % at most in the sample |
| `colder_supply` | note | t1 is below t2 | rare, and possible while the heat is off |
| `unknown_status` | note | the profile does not know a status code | shown as the meter wrote it |

<!-- BEGIN GENERATED: heat-check -->
Over 338 days with readings and heat the largest difference is 0.03 Gcal (16.01.2026: meter 6.43, computed 6.4) and the largest share 2.2 % (04.08.2026: 0.82 against 0.8). On 09.11.2026 it is 0.01 Gcal (3.2 against 3.19). On 11.11.2026 it is 0 Gcal (2.68 against 2.68).
<!-- END GENERATED -->

- **What must stay quiet.** From 9 to 11 November 2026 the daily volume falls from 247.0 to 75.6 m³ while the heat stays near 3 Gcal: a real change of mode. There is therefore no check on jumps from day to day, and none may be added without a file that needs it.
- **What `heat_mismatch` catches:** heat in GJ read as Gcal (21 October would be 11.77 against 2.80), litres read as cubic metres, two columns exchanged.
- The answer belongs to the value: if the day gets another value, the check asks again. An answer can't be changed, but the day can be corrected afterwards.
- Lost hours and missing days are not checks. `periods` asks for the cause of the one and estimates the other.
- A check that fires for a day of a closed period is shown and stops nothing by itself.
- Which checks run is chosen by quantity. A water meter has only `negative`, `future_day` and `total_restarted`.

## Where a value came from

A revision names its file and line, or the person, the moment and the reason. `GET` of a reading gives all revisions of the day, newest first, and says which counts and why. For a file: import, name of the file, line, who uploaded it and when. With the reading's id in the statement, a cell of a journal leads there in two requests (S-12). The interface shows it when a cell is opened (C-16).

## What another module asks

| Operation | Answers |
| --- | --- |
| `metering.find_meter` | the meters with a serial number in one organisation, the ended ones too: point, building, model, first and last day |
| `metering.accept` | takes the days of one import with upload time and lines. Gives the numbers of days that are new, changed, the same, stored without counting, offered, and outside every meter with this serial number, and the lines that a check refused. May be repeated: a value that this import has brought already is "the same" |
| `metering.points` | points and their meters, by ids or for an organisation |
| `metering.days` | for a point and a range: each day with the value that counts, its source, an undecided offer and the results of the checks |
| `metering.quantities` | the list |
| `metering.check` | the results of the checks for a row of days that is not stored, for the trial of a profile |
| `metering.replace_meter`, `metering.change_opening_day` | for `periods` only |

A day of a file that lies in no meter with this serial number (before the opening day, or in a gap) is not stored. The import says how many there were. If the opening day is corrected later, the import can be [read again](ingestion.md#reading-an-import-again).

## Errors

`metering.meter`, `metering.point`, `metering.reading` (not found); `metering.serial_taken`, `metering.name_taken` (conflict); `metering.opening_day`, `metering.day_outside`, `metering.day_in_future`, `metering.values` with the check's code and the field (invalid); `metering.no_offer` when a choice was made already (conflict).
