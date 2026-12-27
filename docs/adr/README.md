# Architecture decisions

One decision per file. To change an accepted one, write a new one that supersedes it. The scenarios that judged them are in [Architecture scenarios](../spec/system/scenarios.md), the result in [Architecture](../spec/system/architecture.md).

| No. | Decides |
| --- | --- |
| [0001](0001-one-program-made-of-modules.md) | one program made of five modules, and who owns which data |
| [0002](0002-contracts-and-events.md) | how modules use each other: calls and events |
| [0003](0003-customer-isolation.md) | superseded by 0007 |
| [0004](0004-configuration-and-drivers.md) | what is set up in the interface and what needs code |
| [0005](0005-storage-and-migrations.md) | PostgreSQL, the shape of readings, files, migrations |
| [0006](0006-what-comes-from-wtrain.md) | what is taken from WTrain, what is not, and the proof |
| [0007](0007-users-and-organisations.md) | users, organisations, subscriptions, and how one organisation's data stays away from the others |
| [0008](0008-work-at-a-set-time.md) | proposed: timers live in `accounts`, and an event a day tells the others |
| [0009](0009-pdf-from-the-excel-file.md) | proposed: LibreOffice in a container makes the PDF from the Excel file |
| [0010](0010-a-serial-number-can-be-corrected.md) | proposed: a serial number can be corrected, and then an event says so; replaces one half-sentence of 0007 |
| [0011](0011-public-pages-as-finished-html.md) | proposed: public pages are finished HTML, made when the interface is built |

The measurements come from the branch `spike/modules`, commit `b5bd9b6`, and those of ADR-0007 from `spike/users`, commit `bb60e2b`, the newer one. Neither is ever merged. Their tests are `backend/tests/`; the numbers were taken on 26 December 2026 on one Windows laptop with PostgreSQL 18.7 in Docker, so compare them with each other and not with a server.
