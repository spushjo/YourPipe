# Metering

Summary: metering points and meters, opening readings, replacing or resetting a device, which value of a day counts and how a change is traced, what a person may type, and the checks on readings.
Read this when: you build in the module `metering`, accept or read readings, add or change a check, or need to know why a day has the value it has.

Fields are in [data-model.md](data-model.md#entities-of-metering). How a file becomes readings is in [ingestion.md](ingestion.md). What a missing day or lost hours do to a period is in [periods.md](periods.md). A rule without a source is my own choice.

## Adding a meter

A keeper adds the metering point and its first meter together, in one request. A building may have several points; each has its own periods and journals.

| Asked | Rule |
| --- | --- |
| Name of the point | proposed "Ввод 1", "Ввод 2"; unique in the building |
| Resource | heat, if the request names none. Water and electricity can be stored and totalled (D-13) and are not offered in the interface |
| Serial number | 1 to 40 characters, spaces around it removed; compared without regard to the case of letters; leading zeros count. If a meter in use of the same organisation has it, the answer is `metering.serial_taken` with the building's address. In use means: no last day, and its point is not archived |
| Model | from the list of `ingestion`, or typed (1 to 60 characters). A typed one is no error: its files wait until a profile exists |
| Opening day | the date of the opening readings, not after today and not before 1 January 2000. The first period starts the day after (D-35) |
| Opening readings | heat in Gcal, supply and return volume in m³, hours worked: what the meter had counted by the end of that day. All four are needed, from 0 to 999 999 999. For another resource, the running totals that are known, at least one |
| Where they were read | 1 to 200 characters, such as "журнал за сентябрь" or "табло прибора". It is printed on the first journal |

If the last journal by hand has cubic metres under the heading of tonnes, as the sample does (E-06), that figure is typed as volume. The mass is not asked: the tonnes start at 0 (D-19). The page says so beside the field, and that the date is the last day of the old journal.

**The device.** Within an organisation, a serial number names one device. A new row of `meter` gets the `device_id` of an earlier row with this number, whether that one ended, is archived or was taken back, and otherwise a new one. So readings that were stored before are there at once.

**Example.** The sample moves to the platform after `10.26`, the sheet that ends on 5 October 2026. Opening day 5 October, heat 146.22, supply volume 30 087.5, return volume 30 079.62, hours 3 170.46. The first period begins on 6 October.

### Correcting what was typed

- **Serial number and model** can be corrected at any time, with a reason. They belong to the device, so all rows with its `device_id` change together. A number that another device of the organisation has or ever had is refused (`metering.serial_taken`). The event `metering.meter_changed.v1` carries the new number ([ADR-0010](../adr/0010-a-serial-number-can-be-corrected.md)), and files that waited for it are taken up. **What files brought under the wrong number was measured by another device.** So a corrected number takes all of it away in the same step, with a revision without values for each such day, and `ingestion` reads those files again: they go to the meter that has their number, or wait for it. Typed days stay, because a person meant this place. Before it is confirmed, the dialog says how many days will go. A number that differs only in the case of its letters is the same number, and nothing goes. Journals that exist keep the old one; a journal made or made again afterwards prints the new one ([what a journal freezes](journals.md#closing-a-period-and-making-its-journal)).
- **Opening readings** can be corrected at any time, with a reason. In a closed period this changes printed numbers and leads to a correction (D-25). The event is the same.
- **The opening day** can be corrected only through `periods`, because it moves the edge of a period: as long as the meter's first period is open ([rule](periods.md#a-meter-that-is-replaced-or-reset)).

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
- **The days of a meter** are those after its opening day, up to and including its last day. The opening day itself is not one of them: its readings close what was before.
- The days after the last day of the old meter, up to and including the opening day of the new one, are a **gap**: visible, without a journal, never estimated. If both dates are the same, there is none. A device that was changed at noon has no whole day then, so that day is a gap.
- A stored reading counts only on a day of a meter with the same device (`device_id`). So after a replacement nothing of the old device counts any more after its last day. After a reset the readings after the new opening day count for the new meter, because the device is the same. Files that waited for the new serial number are taken up.
- No unit of the subscription is claimed or released.
- A replacement entered by mistake can be [taken back](periods.md#a-meter-that-is-replaced-or-reset) as long as no journal rests on it; then it is entered again.
- The request goes to `periods`, which refuses it when closed periods stand in the way ([rule](periods.md#a-meter-that-is-replaced-or-reset)) and then calls `metering.replace_meter`. `metering` alone could not know.

**Example.** Reset: last day 23 March 2026, opening day 25 May 2026, heat 17.551, supply volume 525.491, reason "после ремонта". The 63 days from 24 March to 25 May are a gap, and the next period starts on 26 May.

## Archiving a metering point

A keeper archives a point that is no longer used. That is allowed at any time, also after the subscription lapsed (D-38) and in an archived or locked building.

- It releases its unit and leaves the overview. Its readings and journals can be read; nothing in it can be changed (`metering.point_archived`), a file for its meter waits, and no new periods begin.
- Its meter keeps no last day but is no longer in use, so its serial number is free. Whoever moves a device to another building archives the point here and adds the meter there.
- **Restoring** claims a unit (`accounts.unit_limit`) and needs the number to be free (`metering.serial_taken`). Periods are then made up to today. After a long pause the keeper usually records new opening readings, so that the pause is a gap.
- The events are `metering.point_archived.v1` and `metering.point_restored.v1`.

## Which value counts

Every value a day ever had is kept as a revision (`reading`), and no row ever changes. What counts follows from the rows. No field says it, so nothing has to be kept in step, and it doesn't matter in which order files were read.

- **The file's value.** What an import says about a day is its last revision of that day. The file's value is that of the import whose file was uploaded last (`uploaded_at`), among those that have the day. So between two files the later upload counts (D-31), and one that waited for a week doesn't win over one uploaded in between.
- **A person's decision** is a revision with the source `hand`. Either it has values, which the person typed or kept, or it has none, which means "take the file's". The last decision holds.

> If the last decision has values, they count. Otherwise the file's value counts. If there is none, the day has no value.

- **Offer** (D-31). While typed values count and the file's value is another one, the file's value is offered: the keeper chooses, and until then the period can't be closed. Nothing is asked about a value that the keeper knew already: one that is equal to a revision older than their decision.

| What happens | Stored |
| --- | --- |
| a file has the day | a revision with import, line and moment of upload; nothing if this import said the same last time, so a repeat has no effect |
| a file is read again and gives no value for the day: its row is gone, refused or can't be read | a revision of this import without values; the day falls back to the next file. A day that is now [outside](#what-another-module-asks), because the meter was replaced or moved since, is not meant: it keeps what it has |
| a person types values | a decision with these values and the reason |
| they choose the typed value | a decision that repeats values and reason, with `decided_on`, the revision they decided against |
| they choose the file's value, or take back what was typed | a decision without values, with `decided_on`; for taking back also a reason |

- Two values of files are "the same" if they are equal in every quantity and in the status codes. A typed value and a file's are the same if heat, both volumes, both temperatures and the hours worked of the day are equal. `24` and `24.00` are equal.
- **A typed value that a file confirms stays typed** and is marked as entered by hand, because that is what happened. The day shows that the file says the same, and the keeper can take the file's by the same request as for an offer.
- A person decides about what they saw. The request names the newest revision they had before them; if there is a newer one by then, the answer is `metering.day_changed`, and the page shows it.
- An offer on a day of a **closed** period reopens nothing, because the value that counts has not changed. It stops the next period from being closed, like a correction, so that a doubt about a sent number is not carried on.
- When the value that counts changes, or an offer appears or is gone, `metering.readings_accepted.v1` is published with the point and the first and last day concerned.

**Example.** 22 October 2026 has no reading when the journal is made. Suppose the keeper types 2.80 Gcal on 24 October: revision 1. The file of November brings 2.78 Gcal and 271.9 m³ as revision 2, and it is offered. They choose the file: revision 3 has no values, and the day is a reading of the file, line 5.

### Typing a day

A keeper types a day that is missing or corrects one that is wrong (D-31): heat, supply and return volume, both temperatures and hours worked, all of them, and a reason of 1 to 500 characters. When they correct, the fields hold the values that count now.

- It is one of the [days of the meter](#replacing-or-resetting-a-meter) and not after today.
- The limits below that refuse a line refuse a typed day too.
- A typed day is a real reading, not an estimate: it counts in means, may be repeated by an estimate, and is marked on the journal as entered by hand. Somebody read a display or a printout and says so. This is my choice; to guess a day, there is the estimate.
- **Taking it back,** with a reason, is possible while a typed value counts. The day returns to the file's value, also if that one had been turned down, or it is missing again.
- A file's value can be replaced by a typed one and not simply removed.

## Checks on readings

A check compares a day with physics, with the day before, or with its neighbours. It is computed from the values that count whenever days are read, and stored nowhere. The severity says what it stops:

- **refuse**: the line is not taken. The day has no reading, and the import shows the line with its reason.
- **ask**: the value is taken and shown as suspicious. A keeper confirms it with a note or types the right one. Until then the period can't be closed: `periods.unanswered_checks`.
- **note**: shown at the day, stops nothing.

| Code | Severity | Fires when | Why this limit |
| --- | --- | --- | --- |
| `hours_range` | refuse | hours worked below 0 or above 24 | a day has no more |
| `negative` | refuse | heat, a volume or a running total is below 0 in the file | the form has no place for it, and a sum would hide it |
| `temperature_range` | refuse | a temperature below 0 or above 150 °C | the density formula holds for 0 to 150 °C; the sample has 18.30 to 105.41 |
| `future_day` | refuse | the day is after the day the file was uploaded | the meter's clock, or the order of day and month, is wrong |
| `heat_mismatch` | ask | the heat differs from the supply mass in tonnes × (t1 − t2) ÷ 1000 by more than 0.05 Gcal **and** by more than 5 % of the meter's heat | one tonne that cools by one degree gives 0.001 Gcal. The mass is that of [periods.md](periods.md#mass). Figures below |
| `return_above_supply` | ask | the return volume is above the supply volume by more than 2 % of it and more than 1 m³ | two flow meters never agree exactly. Figures below |
| `heat_without_hours` | ask | hours worked are 0 and heat or a volume is above 0 | the two contradict each other |
| `total_restarted` | ask | a running total is lower than the last one known before it, the opening reading included | the device was reset or changed: the answer is usually to [record it](#replacing-or-resetting-a-meter) |
| `repeated_day` | ask | heat, both volumes and both temperatures equal those of another of the 31 days before, and the heat is above 0 | the sample's 19 copied days all do (E-01), its 313 real days and the meter's own file never |
| `supply_above_return` | note | the supply volume is above the return volume by more than 5 % of it | a leak, or water taken from the network. Figures below |
| `colder_supply` | note | t1 is below t2 | rare, and possible while the heat is off |

<!-- BEGIN GENERATED: heat-check -->
Over 338 days with readings and heat the largest difference is 0.03 Gcal (16.01.2026: meter 6.43, computed 6.4) and the largest share 2.2 % (04.08.2026: 0.82 against 0.8). On 09.11.2026 it is 0.01 Gcal (3.2 against 3.19). On 11.11.2026 it is 0 Gcal (2.68 against 2.68).

The return volume is above the supply volume on 51 of 345 days, by 0.97 % at most; the supply volume is above the return volume by 3.14 % at most.

| If a profile | `heat_mismatch` asks on, of 338 days | Then |
| --- | --- | --- |
| is right | 0 |  |
| takes GJ for Gcal | 338 | 21 October 2026 would be 11.76 against 2.8 |
| exchanges t1 and t2 | 338 |  |
| exchanges V1 and V2 | 0 | `return_above_supply` asks on 92 |
<!-- END GENERATED -->

- **What must stay quiet.** From 9 to 11 November 2026 the daily volume falls from 247.0 to 75.6 m³ while the heat stays near 3 Gcal: a real change of mode. There is therefore no check on jumps from day to day, and none may be added without a file that needs it.
- **Volumes that were exchanged** in a profile are the one mistake these checks see only on some days. The trial of a profile shows the titles beside the quantities, and whoever publishes it looks at them.
- **`total_restarted` needs a file with running totals.** The Эльф-03's file has none, so nothing tells the platform that its totals began again. The keeper has to know, as they do today.
- **An answer belongs to the day's values.** It holds for every later revision of the day with the same values, and asks again only when the day gets others; a change on a neighbouring day doesn't matter. It has a note of 1 to 500 characters and can't be changed, but the day can be corrected afterwards.
- A status code that the profile doesn't know is no check: `ingestion` lists it with the import, and the day shows the code as the meter wrote it.
- Lost hours and missing days are not checks. `periods` asks for the cause of the one and estimates the other.
- A check that fires for a day of a closed period is shown and stops nothing by itself.
- `metering` and `periods/calc` each have the density formula, because a contract holds no rules ([ADR-0002](../adr/0002-contracts-and-events.md#decision)). Both are tested against `tools/reference/expected/density.json`.
- A typed day has no running totals. The total of a day is always the file's, also while a typed value counts, so correcting one day doesn't take the value from the next.
- Which checks run is chosen by quantity. A water meter has only `negative`, `future_day` and `total_restarted`.

## Where a value came from

A revision names its import and line, or the person, the moment and the reason. `GET` of a day gives all its revisions, newest first, and says which counts and why. `metering` doesn't know files: the name, who uploaded it and when is what `ingestion` answers for the import's id. So a cell of a journal, whose statement has the reading's id, leads to file, line and person in two requests (S-12). The interface shows it when a cell is opened (C-16).

## What another module asks

| Operation | Answers |
| --- | --- |
| `metering.find_meter` | the meters with a serial number in one organisation, those that ended or are archived too: point, building, model, opening and last day, in use or not |
| `metering.accept` | takes the days of one import for one metering point, with moment of upload and lines, as the whole of what this file says. Gives the numbers of days that are new, changed (also those the file has no more), the same (also a value that was turned down before), older than what counts, offered, outside, and to be checked, and the lines that a check refused. May be repeated |
| `metering.points` | points with their names and all their meters, by ids, for a building or for an organisation |
| `metering.days` | for a point and a range: each day with the value that counts, its source and reason, an open offer, the results of the checks and which of them are answered |
| `metering.quantities` | the list |
| `metering.check` | the results of the checks for a row of days that is not stored, for the trial of a profile |
| `metering.replace_meter`, `metering.take_back_replacement`, `metering.change_opening_day` | for `periods` only |

A day of a file that is no [day of the device](#replacing-or-resetting-a-meter) at this point (on or before the opening day, in a gap, after the last day) is not stored. The import says how many there were. If the opening day is corrected later, the import can be [read again](ingestion.md#reading-an-import-again).

## Errors

`metering.meter`, `metering.point`, `metering.reading` (not found); `metering.serial_taken`, `metering.name_taken`, `metering.point_archived`, `metering.day_changed`, `metering.no_offer` when there is nothing to choose, `metering.not_typed` when no typed value counts, `metering.no_check` when the day has no such question (conflict); `metering.too_many_points` (limit); `metering.opening_day`, `metering.last_day`, `metering.day_outside`, `metering.day_in_future`, `metering.values` with the check's code and the field (invalid). A text that is missing or too long is `platform.invalid` with its field, as [everywhere](api.md#conventions).
