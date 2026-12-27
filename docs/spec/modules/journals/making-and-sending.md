# Making and sending

Summary: suppliers and contract data, making a journal and making it again, sending, accepting, returning, and old journals.
Read this when: you need to know whether a journal can be made or sent, what it freezes, or what a mark changes.

A rule without a source is my own choice.

## Suppliers and contract data

- A keeper or administrator adds a **supplier** with a name and one of the published templates. One supplier serves any number of buildings of the organisation. The first version has one template (D-12), and it is chosen already.
- A supplier that is archived can't be chosen any more and stays where it was chosen. It doesn't come back; one with the same name can be added.
- A building gets a supplier and a **due day**, the day of the month on which the supplier wants the journal. Both may be missing. Without a supplier, the template marked as standard is used; without a due day there is no [reminder](../accounts/messages.md#what-people-are-told).
- **Contract data and device settings** are the fields that the template asks for: some for the building, some for the metering point. Values are texts of up to 200 characters. When a meter is replaced, the settings of its point stay. If its newest meter was added after they were last saved, the answer says `to_check`, and the page asks to check them until they are saved again, changed or not. Serial number and model come from the meter.
- What is empty is listed on the page of the period before closing, and stops nothing (D-20): on all 13 sheets of the sample they are empty.
- A change counts for journals made afterwards. It never leads to a corrected journal by itself, because no figure changed; the same holds for the serial number and model. A keeper can [make the journal again](#making-a-journal-again).

| Field | For | On the form |
| --- | --- | --- |
| `contract_number`, `identifier`, `responsible_person`, `phone` | building | rows 1 and 3 |
| `cutoff_1`, `cutoff_2`; `lower_1` to `lower_3`; `upper_1` to `upper_3` | point | row 6: Gо1, Gо2; Gн1 to Gн3; Gв1 to Gв3 |
| `pulse_1` to `pulse_3` | point | row 6: С1 to С3 |
| `cold_water_temperature`, `clock_change`, `scheme`, `power_1`, `power_2`, `report_hour`, `sensor_type`, `heat_control` | point | row 6: tхк, ПЛ, СП, КД1, КД2, ЧР, ТС, AQ |

## Closing a period and making its journal

One request closes the period and orders the journal. It carries the journal's id, the period and the fingerprint of the figures.

1. `journals` checks its own blockers. They concern the period before **of the same meter**; a replaced meter's last journal doesn't hold up the new one's:

| Code | Until |
| --- | --- |
| `journals.earlier_returned` | the newest journal of the period before is not `returned` |
| `journals.earlier_unsent` | if any journal of the period before was ever sent, and that mark was not taken back, its newest journal is `sent` or `accepted` and was made from the newest statement (D-25) |

   A period before whose journal was never sent stops nothing: some suppliers take several months at once.

2. It calls `periods.close` ([blockers](../periods/closing.md#closing)), and gets the statement and the meter's serial number and model.
3. It stores the journal with these two, the contract data, address and names of this moment, and the version of the template, and publishes `journals.journal_requested.v1`.
4. The consumer `journals.make` fills the workbook, has the [PDF made](../../../adr/0009-pdf-from-the-excel-file.md), and stores both files and the mark `ready` in one transaction; if the journal has a mark already, it does nothing. After eight failures the mark is `failed`, and the page offers to try again.

If the process dies between 2 and 3, the period is closed and has no journal. The same request finishes the work, and the page of a closed period without a journal offers it.

## Making a journal again

The same request serves a closed period. It goes through these steps in order:

1. **If the period has open corrections, it is closed again,** with all blockers and the fingerprint. The new statement is the newest.
2. **If the newest statement has no journal yet,** one is made from it. This is also the way on after a process died in between.
3. **If it has one,** the state of its newest journal decides:

| State | Then |
| --- | --- |
| being made | refused: `journals.being_made` |
| `ready`, `failed` | a new journal from the same statement, with today's contract data |
| `returned` | the same: often only the contract number was missing |
| `sent`, `accepted` | refused: `journals.nothing_new` |

An older journal of the period that was never sent is marked `replaced` in the same transaction. One that was sent stays as it is, and the new one stands beside it as a **corrected journal**. `correction_number` is the number of journals of this period that were sent before, without those whose mark `sent` was taken back. So a journal that was replaced before it was sent uses up no number, and the supplier never misses one.

## Sending, accepting, returning

People deliver the paper outside the platform and record it here (D-20).

- **Sent**, with the day: not before the period's last day and not after today. Only a journal that is `ready`. It must hold what is true now: if the period has [open corrections](../periods/closing.md#changes-after-closing), or the journal was not made from the newest statement, the answer is `journals.outdated`. One case is allowed: the day given is before the day on which the first of these corrections was found. Then the paper was out already, and a corrected journal follows.
- **Accepted**, with the day. **Returned**, with day and reason (1 to 500 characters); also after it was accepted. Nothing requires a journal to be accepted: the next period waits only for a corrected or returned one.
- A mark set by mistake can be taken back as [States](../../system/states-and-invariants.md#states) says.
- Each mark a person sets or takes back publishes `journals.journal_marked.v1`. A returned journal is a message to the others who work on it.
- The sent files can be downloaded for as long as the organisation's data exists. Next to a corrected journal the page lists the earlier ones with their marks, and what changed, in the words of the [second sheet](form.md#what-changed).

**October 2026.** The first journal has the correction number 0 and is sent on 24 October. The November file brings two real days; the period gets two corrections. The keeper closes October again: journal 1, "Исправленный журнал № 1", beside the old one. Once it is marked as sent, November can be closed.

## Old journals

D-30, C-18. A keeper uploads journals from before the platform to a building: any file up to 20 MB, with a note such as the month. They are stored byte for byte, listed, and never read. The same file twice in a building is stored once. One uploaded by mistake can be hidden, with a reason; it is not deleted while the organisation exists (D-24). An organisation can hold at most 5 GB of them: `journals.old_journals_full`.
