# Metering points and meters

Summary: adding a metering point and its meter, opening readings, correcting them, replacing or resetting a device, and archiving.
Read this when: you change anything about a metering point or a meter.

A rule without a source is my own choice.

## The place and the device

A **metering point** is the place where heat enters a building. It has a name and stays. A **meter** is the device there, together with one unbroken chain of running totals. When the device is replaced, or the same device starts its totals again (D-35), the old meter gets a last day and a new row begins, with its own opening readings. So the Эльф-03 no. 19503113 of the sample is two rows: one until March 2026, one from May (E-07). Both have the same serial number.

One journal covers one period of one meter, so it names one device. Readings belong to the point and name the device. Each day of a point belongs to at most one meter.

Alternative considered: one row for each device and a table of its chains. It would need a third level in every query and would change nothing a person sees.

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

## Correcting what was typed

- **Serial number and model** can be corrected at any time, with a reason. They belong to the device, so all rows with its `device_id` change together. A number that another device of the organisation has or ever had is refused (`metering.serial_taken`). The event `metering.meter_changed.v1` carries the new number ([ADR-0010](../../../adr/0010-a-serial-number-can-be-corrected.md)), and files that waited for it are taken up. **What files brought under the wrong number was measured by another device.** So a corrected number takes all of it away in the same step, with a revision without values for each such day, and `ingestion` reads those files again: they go to the meter that has their number, or wait for it. Typed days stay, because a person meant this place. Before it is confirmed, the dialog says how many days will go. A number that differs only in the case of its letters is the same number, and nothing goes. Journals that exist keep the old one; a journal made or made again afterwards prints the new one ([what a journal freezes](../journals/making-and-sending.md#closing-a-period-and-making-its-journal)).
- **Opening readings** can be corrected at any time, with a reason. In a closed period this changes printed numbers and leads to a correction (D-25). The event is the same.
- **The opening day** can be corrected only through `periods`, because it moves the edge of a period: as long as the meter's first period is open ([rule](../periods/closing.md#a-meter-that-is-replaced-or-reset)).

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
- A replacement entered by mistake can be [taken back](../periods/closing.md#a-meter-that-is-replaced-or-reset) as long as no journal rests on it; then it is entered again.
- The request goes to `periods`, which refuses it when closed periods stand in the way ([rule](../periods/closing.md#a-meter-that-is-replaced-or-reset)) and then calls `metering.replace_meter`. `metering` alone could not know.

**Example.** Reset: last day 23 March 2026, opening day 25 May 2026, heat 17.551, supply volume 525.491, reason "после ремонта". The 63 days from 24 March to 25 May are a gap, and the next period starts on 26 May.

## Archiving a metering point

A keeper archives a point that is no longer used. That is allowed at any time, also after the subscription lapsed (D-38) and in an archived or locked building.

- It releases its unit and leaves the overview. Its readings and journals can be read; nothing in it can be changed (`metering.point_archived`), a file for its meter waits, and no new periods begin.
- Its meter keeps no last day but is no longer in use, so its serial number is free. Whoever moves a device to another building archives the point here and adds the meter there.
- **Restoring** claims a unit (`accounts.unit_limit`) and needs the number to be free (`metering.serial_taken`). Periods are then made up to today. After a long pause the keeper usually records new opening readings, so that the pause is a gap.
- The events are `metering.point_archived.v1` and `metering.point_restored.v1`.
