# Decisions

What the project may rely on. `/discover` writes this file and nobody else does; `tools/kit/check.py` reads it, so keep the format: one row per decision, five columns.

- **Status**: `decided` when a person said so, `default` when the setup chose it and nobody has objected, `open` when somebody still has to answer. A default can be overturned at any time; say so in `/discover`.
- **Blocks**: what can't be finished while the decision is open: a stage (`architecture`, `spec`, `design`, `backlog`, `build`) or a spec document (`03-periods`), separated by commas. `-` for nothing.

| ID | Decision | Status | Blocks | Source |
| --- | --- | --- | --- | --- |
| D-01 | One hosted service for many customers. A customer manages several organisations, an organisation manages buildings, a building has meters. A user sees only their own organisations and what belongs to them. | decided | - | owner, 2026-12-26 |
| D-02 | A day without readings when the journal is due is entered as an estimate and marked as one. When the real readings arrive, the difference is settled. | decided | - | owner, 2026-12-26 |
| D-03 | No meter model is built into the code. A new model is set up by an administrator in the interface, and later the same goes for remotely polled models. | decided | - | owner, 2026-12-26 |
| D-04 | The limit of D-03: a model that uses a known file format or a known protocol needs only configuration. A new protocol needs one driver, added in one place. | default | - | setup; no configuration can describe a protocol nobody has implemented |
| D-05 | Customers pay by subscription, counted in buildings or in meters. | decided | - | owner, 2026-12-26 |
| D-06 | Sessions run mostly unattended. A person reviews and merges every pull request. | decided | - | owner, 2026-12-26 |
| D-07 | The backend is cut into slices, so that parts of it can become separate services later. | decided | - | owner's brief |
| D-08 | The design is built on the DTF design system, as WTrain's is. | decided | - | owner's brief; WTrain ADR-0023 |
| D-09 | Only DTF's look is followed. Its name, logo, illustrations, fonts, icon paths and code stay out of the product, because it reproduces a live site that belongs to others. | default | - | setup, after WTrain ADR-0023; have the rights checked before launch |
| D-10 | WTrain's stack stays: Go and Vue 3. PostgreSQL replaces SQLite because of D-01. | default | - | setup; `/architect` confirms or replaces it |
| D-11 | In the first version a person uploads files. Polling comes later, behind a contract the first version already has. | default | - | setup |
| D-12 | The first journal the platform produces is the sample's form, in Excel and PDF. The form is a template, not code. | default | - | setup |
| D-13 | Heat comes first. The data model must also hold water and electricity, which is shown on paper and not built. | default | - | setup, from "a broad general solution" |
| D-14 | Documents and code are in English, the interface in Russian. | default | - | setup, as in WTrain |
| D-15 | The repository is private, because it holds a customer's files. | default | - | setup; WTrain's is public |
| D-16 | Which estimate the heat supplier accepts for a missing day, and in which form the difference is settled afterwards. | open | 03-periods | questions Q-01 and Q-02 |
| D-17 | What sets a period's last day, and when a period is split. | open | 03-periods | questions Q-03 and Q-04 |
| D-18 | When lost hours call for a correction, and when they don't. | open | 03-periods | question Q-05 |
| D-19 | Whether the tonnes columns hold volume or mass. | open | 03-periods, 04-journals | question Q-06 |
| D-20 | Who checks, signs and sends a journal, in which form, and what makes a supplier return it. | open | 04-journals | questions Q-07 and Q-08 |
| D-21 | Which other meter exports the first version must read. | open | 02-readings | question Q-09 |
| D-22 | The roles inside a customer, and what the studio's support may see. | open | 05-accounts | question Q-12 |
| D-23 | What a subscription counts and when, and what happens at its limit or when payment lapses. | open | 05-accounts | question Q-13 |
| D-24 | Where the data may be kept, and for how long. | open | 09-operations | question Q-14 |
