# Data model

Summary: the main records and how they hang together, what may never change, and the states a file, a period and a journal go through.
Read this when: you make or change a table, wonder where a fact is stored, or build a step that moves a file, a period or a journal on.

This is the shape the rules rely on, in the words of the [glossary](../../discovery/glossary.md). Columns, helper tables and indexes are settled by whoever builds them, with the code. Which module owns what is in [Architecture](architecture.md#modules); how rows are kept apart, in [ADR-0007](../../adr/0007-users-and-organisations.md#decision).

## The main records

```mermaid
erDiagram
  USER ||--o{ MEMBERSHIP : "has a role by"
  ORGANISATION ||--o{ MEMBERSHIP : "lets in by"
  USER ||--o| SUBSCRIPTION : "pays for"
  SUBSCRIPTION |o--o{ ORGANISATION : covers
  ORGANISATION ||--o{ BUILDING : manages
  BUILDING ||--o{ METERING_POINT : "is measured at"
  METERING_POINT ||--o{ METER : "has one after the other"
  METERING_POINT ||--o{ READING : has
  METER ||--o{ READING : gave
  ORGANISATION ||--o{ UPLOAD : receives
  UPLOAD ||--o{ IMPORT : "holds files"
  DEVICE_PROFILE |o--o{ IMPORT : reads
  IMPORT |o--o{ READING : brought
  METER ||--o{ PERIOD : "is reported in"
  PERIOD ||--o{ STATEMENT : "is frozen as"
  STATEMENT ||--o{ JOURNAL : "is printed as"
  SUPPLIER |o--o{ BUILDING : "bills"
  JOURNAL_TEMPLATE ||--o{ JOURNAL : "gives its form to"
```

What the picture can't say, and what is easy to get wrong:

- **The user pays, the organisation owns.** A subscription covers organisations; it opens none of them (D-36).
- **A metering point is a place and stays; a meter is one unbroken chain of running totals.** A new device, or a reset of the old one, is a new meter at the same point ([rule](../customers/buildings-and-meters.md#the-place-and-the-device)). A device with two inputs is a meter at each of two points.
- **A reading is what a meter or a person said about a day.** An estimate, a mass and a share of a sum are none. They are computed, and stored only in a statement.
- **A period is a stretch of days, a statement its figures, a journal the paper.** A period that is closed anew gets a further statement, and a returned journal can be made again from the same one.
- **A device profile, a journal template and the list of quantities belong to the platform**, not to an organisation. Everything else in the picture but the user and the subscription belongs to one organisation and names it.
- A building that was [handed over](../customers/access.md#handing-over-a-building) has two organisations that may read a part of it. How is not decided: it needs an ADR first.

## What may never change

Such a table takes new rows only, and the database refuses the rest. A correction is a further row.

| Record | What a change looks like instead |
| --- | --- |
| uploaded file | another upload |
| reading | a newer reading of the same day; [which one counts](../numbers.md#which-value-counts) is worked out each time |
| statement | a further statement of the same period |
| journal that was made, and its files | a further journal, which names the one it replaces |
| mark on a journal | a further mark, also when one is taken back |
| record of changes | a further entry |

What is stored as it came, what is computed each time and what is frozen when is in [What always holds](../invariants.md#what-is-stored-how).

## The states of a file

```mermaid
stateDiagram-v2
  [*] --> received: uploaded
  received --> accepted: read, all of its points at once
  received --> waiting: something is missing
  waiting --> accepted: it is there now
  accepted --> accepted: read again
  accepted --> waiting: its meter's number was wrong
  waiting --> dropped: a keeper doesn't need it, or the organisation was closed
  dropped --> accepted: a keeper has it read again
```

- **It is taken whole or not at all** (I-12). Bad lines are [named, and don't stop the good ones](../journal/month.md#reading-the-file).
- **A waiting file always says for what**: a meter, a profile, a choice of the keeper, a building that is archived or locked, or us. It is taken up by itself when that is there, never by a second upload; only after a new profile [a person has it read](../meters/models-and-forms.md#an-unknown-meter-model).
- **A file is dropped, not deleted.** A [keeper](../customers/access.md#who-may-do-what) may drop one that waits, such as a scan among the archives; otherwise it would be counted as waiting for ever. It changes no reading, stays in the list with its bytes, and can be read again (our choice).
- The same bytes again are no new file ([rule](../journal/month.md#reading-the-file)).

## The states of a period

```mermaid
stateDiagram-v2
  [*] --> open: its first day has come
  open --> closed: closed with the figures the keeper saw
  closed --> needs_correcting: a printed number is different now
  needs_correcting --> closed: closed anew, or the change was undone
  open --> [*]: made anew with other days
```

- What keeps it open is [one list](../journal/month.md#what-keeps-a-period-open). Only a period without a statement can disappear.
- `needs_correcting` is found out by comparing. **A real reading in place of an estimate doesn't lead there**: it becomes [a line in the next journal](../journal/corrections.md#readings-that-arrive-after-sending).

## The states of a journal

```mermaid
stateDiagram-v2
  [*] --> making: the period was closed, or a journal ordered anew
  making --> made: both files are there
  making --> failed
  failed --> making: asked for again
  made --> sent: handed over, with the day
  sent --> accepted
  sent --> returned: with the reason
  sent --> made: taken back
  accepted --> sent: taken back
  returned --> sent: taken back
```

- **People move it on, not the platform**: they hand the paper over and [record it here](../journal/month.md#the-journal-and-its-marks). Until when a mark can be taken back stands there too.
- A returned journal, or one of a period that was closed anew, stays as it is. Another one is made beside it, or in its place [if it was never sent](../journal/corrections.md#readings-that-arrive-after-sending).
