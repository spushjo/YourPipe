# Closing and correcting

Summary: what a replaced or reset meter does to periods, and further reasons for a corrected journal. Closing itself is in [A month](../../month.md#closing).
Read this when: you write `hard-months`.

Every number here comes from `tools/reference/`. A rule without a source is my own choice.

## What else changes a closed period

[A month](../../month.md#readings-that-arrive-after-sending) has the rules for corrections. `hard-months` adds these reasons for one, all from D-25: another cause of lost hours, if it counts; another figure or document of the supplier; an opening reading that was corrected; a last day that moved because the meter ended earlier. A change that leaves the closing reading alone, such as another cause, stops at its period, because the correction for lost hours is not part of the reading (D-33, a default).

## A meter that is replaced or reset

The request comes to `periods`, which checks what `metering` can't know, calls `metering.replace_meter`, and then makes the new periods. Rules for the dates are in [Replacing or resetting a meter](../metering/meters.md#replacing-or-resetting-a-meter).

- The period that contains the old meter's last day ends on it, whatever its closing day was. Open periods of the old meter after that day are void (`removed_at`). The new meter's first period starts the day after its opening day, like [every first one](dates.md#closing-day-and-periods). So the month has two journals, both with its name, each with one device (D-35).
- **If the last day lies inside the newest closed period,** that period becomes shorter: a correction of the kind `end`, and a corrected journal. This happens when a replacement in the last days of a month is learned of afterwards.
- If the last day lies before the newest closed period, the answer is `periods.closed_after`: a whole journal would have to vanish. In practice it can't arise, because a period without readings of its meter isn't closed without somebody entering the supplier's figure.
- The period of the old meter before the change need not be closed before the new one's periods can be.
- **Taking it back:** a keeper can undo a replacement or reset that was entered by mistake, with a reason, as long as no period of the new meter is closed and the old one's shortened period has not been closed since: otherwise `periods.closed_after`.
  - The old meter has no last day again. The new row and its periods are void. The old meter's periods after its last closed one are [made anew](dates.md#making-periods-anew), without the ends that were moved and the splits that were entered in them. A correction of the kind `end` is gone.
  - Days that were typed for the new row count for the old one after a reset, because the device is the same. After a replacement they are outside.
  - Before it is confirmed, the dialog names the moves and splits that are lost and the number of typed days that will not count.

**The opening day** of a meter can be corrected here as well, while its first period is open. All its periods are [made anew](dates.md#making-periods-anew). Like taking back, it publishes `metering.meter_changed.v1`, so files that wait are looked at again.

**Spring 2026** (E-07): last day 23 March, opening day 25 May. March ends as it was, 63 days are a gap, and the first period of the new chain runs from 26 May. Its end is moved to 22 June.

## Changing a meter that has periods

Replacing, resetting, taking back and a new opening day change two modules. So that nobody closes a period in between, `periods` announces the change in the table `meter_change` (kind `organisation`: `metering_point_id`, `change_id`, `kind`, `started_at`):

1. Under `periods.point` it checks its own [conditions](#a-meter-that-is-replaced-or-reset) and stores the row. If there is a row of another change that is younger than 2 minutes, the answer is `periods.changed`.
2. It calls `metering`. If that refuses, the row is deleted and the refusal is the answer.
3. Under the lock again, it makes the periods [anew](dates.md#making-periods-anew) and deletes the row.

While the row is there and younger than 2 minutes, closing, moving, splitting and a new closing day answer `periods.changed` for this point. If the process dies after step 1, the same request goes on; if nobody repeats it, `periods.begin` makes the periods anew when the event of `metering` arrives and deletes the row, and without an event nothing had changed and the row stops counting by its age.
