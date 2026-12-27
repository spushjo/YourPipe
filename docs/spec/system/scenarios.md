# Architecture scenarios

Summary: twelve situations that hurt if the architecture gets them wrong, each with a pass mark that can be checked. The architecture was chosen by them, and a change to it is judged by them again.
Read this when: you propose a change to the module map, to contracts, events, isolation or storage, or you want to know why a rule in `.claude/rules/backend.md` exists.

They were written before the design. "Files changed" counts files under `backend/` that are not tests, apart from start-up (`backend/cmd/`, `backend/internal/app/`) and `deploy/`.

| No. | Situation | Pass mark | Comes from |
| --- | --- | --- | --- |
| S-01 | A meter model whose file format is new but ordinary is added in the admin interface. | A second format is read after inserting data only: 0 files changed, no restart. | D-03, D-04 |
| S-02 | A new polling protocol arrives. | One new folder and one line that lists it, both in one module. 0 files changed in other modules. | D-04, D-11 |
| S-03 | A user asks by id for a building of an organisation they don't belong to, and either the filter in the query or the protection of the table was forgotten. | The answer is "not found", the same as for an id that never existed, and lists don't contain it. | D-01 |
| S-04 | Real readings arrive for a period whose journal went out last week, and the process dies between saving them and telling anyone. | The sent journal is byte for byte what it was. After a restart there is exactly one correction, even if the news arrives twice. | D-02, E-01 |
| S-05 | A journal from two years ago is produced again, after formulas and templates have changed. | The same bytes, and the same figures with the inputs they came from. Changing them is refused by the database, not only by the code. | `REVIEW.md` |
| S-06 | Polling needs its own process, network and scaling. | `ingestion` runs in a second process with 0 files changed outside it. | D-07, D-11 |
| S-07 | Two unattended sessions build two features in two modules on the same night. Each adds a table, a route, a text and a reaction to an event. | Both branches merge without a conflict, generated files included. | D-06 |
| S-08 | A subscription reaches its limit in the middle of an import, while a colleague adds a meter, perhaps in another organisation it covers. | The count never exceeds the limit, whatever runs at the same time. Nothing is half imported: every file ends either accepted as a whole or waiting with its reason. | D-05 |
| S-09 | One user imports three years of history into several organisations while the others work. | Another user's file, uploaded meanwhile, is accepted within 5 seconds, and their page takes at most twice as long as on an idle system. | D-01 |
| S-10 | An organisation brings a cold water meter. | Its readings are stored and read back without a new table, column or module. | D-13 |
| S-11 | A release goes out while the previous version still serves. | The previous version passes its tests on the new schema. | `REVIEW.md` |
| S-12 | A supplier disputes one value in a journal. | From the journal's cell, two requests lead to the file, the line and the person who uploaded it, or to the rule that estimated it. | D-02, E-01 |

## What was left out

- Hundreds of thousands of meters. The first three customers together have 30 to 300 buildings, by the owner's estimate ([evidence](../../discovery/evidence.md)); S-09 is measured with more than that, and [ADR-0005](../../adr/0005-storage-and-migrations.md) names the size at which to think again.
- Several regions, or a database per organisation. No decision asks for it.
- Work without a connection. Nobody keeps a journal offline, so WTrain's offline queue was [left behind](../../adr/0006-what-comes-from-wtrain.md#decision-left-behind).
