# Readings

Summary: which value of a day counts and how a change is traced, what a person may type, and the checks on readings with their limits.
Read this when: you accept or read readings, add or change a check, or need to know why a day has the value it has.

How a file becomes readings is in [Files](../ingestion/files.md), what a missing day does to a period in [Calculation](../periods/calculation.md). A rule without a source is my own choice.

## Which value counts

Every value a day ever had is kept as a revision (`reading`), and no row ever changes. What counts follows from the rows. No field says it, so nothing has to be kept in step, and it doesn't matter in which order files were read.

- **The file's value.** What an import says about a day is its last revision of that day. The file's value is that of the import whose file was uploaded last (`uploaded_at`), among those that have the day. So between two files the later upload counts (D-31), and one that waited for a week doesn't win over one uploaded in between.
- **A person's decision** is a revision with the source `hand`. Either it has values, which the person typed or kept, or it has none, which means "take the file's". The last decision holds.

> If the last decision has values, they count. Otherwise the file's value counts. If there is none, the day has no value.

- **Offer** (D-31). While typed values count and the file's value is another one, the file's value is offered: the keeper chooses, and until then the period can't be closed. Nothing is asked about a value that the keeper knew already: one that is equal to a revision older than their decision.

| What happens | Stored |
| --- | --- |
| a file has the day | a revision with import, line and moment of upload; nothing if this import said the same last time, so a repeat has no effect |
| a file is read again and gives no value for the day: its row is gone, refused or can't be read | a revision of this import without values; the day falls back to the next file. A day that is now [outside](api.md#what-the-operations-decide), because the meter was replaced or moved since, is not meant: it keeps what it has |
| a person types values | a decision with these values and the reason |
| they choose the typed value | a decision that repeats values and reason, with `decided_on`, the revision they decided against |
| they choose the file's value, or take back what was typed | a decision without values, with `decided_on`; for taking back also a reason |

- Two values of files are "the same" if they are equal in every quantity and in the status codes. A typed value and a file's are the same if heat, both volumes, both temperatures and the hours worked of the day are equal. `24` and `24.00` are equal.
- **A typed value that a file confirms stays typed** and is marked as entered by hand, because that is what happened. The day shows that the file says the same, and the keeper can take the file's by the same request as for an offer.
- A person decides about what they saw. The request names the newest revision they had before them; if there is a newer one by then, the answer is `metering.day_changed`, and the page shows it.
- An offer on a day of a **closed** period reopens nothing, because the value that counts has not changed. It stops the next period from being closed, like a correction, so that a doubt about a sent number is not carried on.
- When the value that counts changes, or an offer appears or is gone, `metering.readings_accepted.v1` is published with the point and the first and last day concerned.

**Example.** 22 October 2026 has no reading when the journal is made. Suppose the keeper types 2.80 Gcal on 24 October: revision 1. The file of November brings 2.78 Gcal and 271.9 m³ as revision 2, and it is offered. They choose the file: revision 3 has no values, and the day is a reading of the file, line 5.

## Typing a day

A keeper types a day that is missing or corrects one that is wrong (D-31): heat, supply and return volume, both temperatures and hours worked, all of them, and a reason of 1 to 500 characters. When they correct, the fields hold the values that count now.

- It is one of the [days of the meter](meters.md#replacing-or-resetting-a-meter) and not after today.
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
| `heat_mismatch` | ask | the heat differs from the supply mass in tonnes × (t1 − t2) ÷ 1000 by more than 0.05 Gcal **and** by more than 5 % of the meter's heat | one tonne that cools by one degree gives 0.001 Gcal. The mass is that of [Mass](../periods/calculation.md#mass). Figures below |
| `return_above_supply` | ask | the return volume is above the supply volume by more than 2 % of it and more than 1 m³ | two flow meters never agree exactly. Figures below |
| `heat_without_hours` | ask | hours worked are 0 and heat or a volume is above 0 | the two contradict each other |
| `total_restarted` | ask | a running total is lower than the last one known before it, the opening reading included | the device was reset or changed: the answer is usually to [record it](meters.md#replacing-or-resetting-a-meter) |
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
- `metering` and `periods/calc` each have the density formula, because a contract holds no rules ([ADR-0002](../../../adr/0002-contracts-and-events.md#decision)). Both are tested against `tools/reference/expected/density.json`.
- A typed day has no running totals. The total of a day is always the file's, also while a typed value counts, so correcting one day doesn't take the value from the next.
- Which checks run is chosen by quantity. A water meter has only `negative`, `future_day` and `total_restarted`.

## Where a value came from

A revision names its import and line, or the person, the moment and the reason. `GET` of a day gives all its revisions, newest first, and says which counts and why. `metering` doesn't know files: the name, who uploaded it and when is what `ingestion` answers for the import's id. So a cell of a journal, whose statement has the reading's id, leads to file, line and person in two requests (S-12). The interface shows it when a cell is opened (C-16).
