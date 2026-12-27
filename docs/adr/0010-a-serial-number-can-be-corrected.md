# ADR-0010: A serial number can be corrected, and then an event says so

Status: Proposed

Date: 2026-12-26

## Context

[ADR-0007](0007-users-and-organisations.md#decision) lets an event carry a serial number where a consumer has to look for one, and says of the number and id in `metering.meter_added.v1` that "neither ever changes". But people type serial numbers, and mistype them. If a wrong one could not be corrected, the files of the right device would wait for ever, and every journal would name a device that doesn't exist.

## Decision

This replaces that half-sentence of ADR-0007; the rest of it stands.

- A meter's **id** never changes. Its **serial number** and model can be corrected, with a reason ([rule](../spec/modules/metering/meters.md#correcting-what-was-typed)).
- `metering.meter_added.v1` keeps the number the meter was added with. A correction publishes `metering.meter_changed.v1` with the meter's id and the number it has now.
- A consumer uses the number of an event only to find what waits for it, and then asks `metering` for the meters with this number. So an old event can't bring an old number back.

## Alternatives

- **Replacing the meter by a new row.** It would need a last day, new opening readings and a new period, for a slip of the finger.
- **No number in events.** `ingestion` would have to ask `metering` about each waiting file at each change of any meter.

## Consequences

- `ingestion.import` listens to both events.
- Files that were accepted under the wrong number belong to another device. `metering` takes their days away with the correction, and `ingestion` reads them again. Closed periods get corrections by this, which is right: their journals showed another building's heat.
- A journal keeps the number that was printed on it ([what a journal freezes](../spec/modules/journals/making-and-sending.md#closing-a-period-and-making-its-journal)).
