# Architecture decisions

One decision per file. To change an accepted one, write a new one that supersedes it. The scenarios that judged them are in [scenarios.md](../spec/scenarios.md), the result in [architecture.md](../spec/architecture.md).

| No. | Decides |
| --- | --- |
| [0001](0001-one-program-made-of-modules.md) | one program made of five modules, and who owns which data |
| [0002](0002-contracts-and-events.md) | how modules use each other: calls and events |
| [0003](0003-customer-isolation.md) | how one customer's data stays away from the others |
| [0004](0004-configuration-and-drivers.md) | what is set up in the interface and what needs code |
| [0005](0005-storage-and-migrations.md) | PostgreSQL, the shape of readings, files, migrations |
| [0006](0006-what-comes-from-wtrain.md) | what is taken from WTrain, what is not, and the proof |

The measurements come from the branch `spike/modules`, commit `b5bd9b6`, which is never merged. Its tests are `backend/tests/`; the numbers were taken on 26 December 2026 on one Windows laptop with PostgreSQL 18.7 in Docker, so compare them with each other and not with a server.
