# States and invariants

Summary: the states of everything that has states, who moves it from one to the next, and what must hold in every release.
Read this when: you change the state of something, or write a test for a rule that must always hold.

A rule without a source is my own choice.

## States

Who or what moves a thing, and what can't be undone. "Lapsed", "open" and similar words in italics are derived and not stored.

| Thing | States and moves | Can't be undone |
| --- | --- | --- |
| user | (link sent) → active, by opening the link and choosing a password → removed, by the person | removed: email and password are erased, the name stays in the records of organisations |
| invitation | open → accepted, by the invited; → withdrawn, by an administrator or a newer one; → *expired* after 7 days | all but open |
| membership | active → ended, by an administrator or the person | ended; a new invitation makes a new one |
| organisation | active → closed, by an administrator → its data removed after 3 years, by the platform | both |
| subscription | *trial*, *paid*, *overdue* (14 days after the last paid day), *lapsed*; each follows from its terms ([table](../modules/accounts/subscription.md#what-a-lapsed-subscription-stops)) | |
| unit | active ↔ locked, by a term with fewer or by the payer; → released, by archiving; → active again, by restoring | |
| building, metering point | active ↔ archived; a building by an administrator, a point by a keeper too | |
| meter | in use → ended with a last day, by a replacement or reset; back, by [taking it back](../modules/periods/closing.md#a-meter-that-is-replaced-or-reset) | the last day, once a period that ends there is closed |
| payment | `created` → `paid`, `failed`, by the provider's message or an answer to our question, or by a platform administrator who looked at the bank; `created` → `failed` also when it could not be started; → `abandoned`, by a newer one; `failed`, `abandoned` → `paid`, if the provider says so later; `paid` → `withdrawn`, only an invoice, by a platform administrator | withdrawn; a paid card payment |
| support access | open → ended, by an administrator, or by time | ended |
| import | `received` → `accepted` or `waiting`, by the platform; `waiting` → `received`, by itself or by a keeper; `accepted` → `received`, by a keeper, or by the platform after a corrected serial number; `waiting` → `dropped`, by a keeper or because the organisation was closed; `dropped` → `received`, by uploading the file again | what an accepted one has brought: it can become neither `waiting` nor `dropped` as long as this counts |
| device profile, journal template | `draft` → `published`, by a platform administrator; → `replaced`, by the next version; → `withdrawn`, by a platform administrator | published: a version never changes again. Withdrawn: it doesn't return, and neither does the version before it; a new one can be made |
| reading | nothing moves it: which one counts [follows from all of a day](../modules/metering/readings.md#which-value-counts) | nothing is deleted |
| period | `open` → `closed`, by a keeper. A closed one has *open corrections* or none | closed: it never opens again, it gets a further statement |
| journal | (making) → `ready` or `failed`, by the platform; `ready` → `sent`, by a keeper; `sent` → `accepted` or `returned`; `accepted` → `returned`; `ready`, `failed` → `replaced`, by a newer one | sent, and the file |
| mail | `waiting` → `sent`, or `failed` after the last attempt | sent, failed |
| full download | `received` → `ready`, or `failed` if a module failed eight times; then its files are deleted after 7 days, and the row after 30 | both |

A mark set by mistake: a keeper may take back `sent`, `accepted` or `returned` by setting the mark before it again, with a reason, as long as no newer journal of the period exists. `sent` can be taken back only on the calendar day on which it was recorded, in the organisation's time zone, because the paper is out. Both marks stay in the record.

## Invariants

Hold always, after any sequence of requests, events and crashes. The test breaks the rule on purpose and must fail.

| No. | Always true | The test that would break it |
| --- | --- | --- |
| I-01 | A user reads and changes only what belongs to an organisation they are a member of, or that opened access to support. An id of another one is answered like an id that does not exist | every route, event and download, asked with ids of another organisation; again with the filters gone, again with row security open |
| I-02 | A sent journal, its files and its statement stay byte for byte what they were | after new readings, a new template, new rules and a new address, compare the files; try `update` and `delete` as the program's role |
| I-03 | Every day of a statement has exactly one source, and the printed journal marks each day that is not a file's reading | close a period with all four sources, and compare the sheet's marks with the statement |
| I-04 | Closing = opening + the sum of the days, and the next period of the same meter opens with this closing | sum the days of every statement in `tools/reference/expected/`; close October again with other readings and look at November |
| I-05 | Every day of a point after its first opening day, up to the end of its last period, lies in exactly one period or in one gap between two meters | move an end, split, replace, reset, take back, change the closing day, in every order; count the days |
| I-06 | An estimate repeats a day of the same meter with real readings and at most 1 lost hour, and never another estimate | a gap whose neighbours are an idle day, an estimate, and another meter's day |
| I-07 | Every value of a day that counts, and every replaced one, names its file and line, or its person, moment and reason | import, correct, import again; ask for the origin of each |
| I-08 | Units that are neither released nor locked never exceed the paid number because of something added, whatever runs at the same time | two hundred additions at once at the limit (S-08) |
| I-09 | One new fact gives one correction, however often its news arrives, and a change that was undone leaves none open | deliver each event twice, and kill the process between the steps (S-04); type a day of a closed period and take it back |
| I-10 | No period is closed while a cause, a choice, an answer to a check or a needed supplier's heat is missing, while an earlier period of the meter is open, or while a correction or a returned journal of the period before is unsettled | for each of them, a period with exactly this one missing |
| I-11 | A mean counts only days with real readings on which the meter worked | June 2026 gives 72.71 °C, October 75.91 °C |
| I-12 | An import is taken whole or not at all | kill the process in the middle of a file of 1 000 days |
| I-13 | No reading, file, statement, journal or record of an organisation is deleted before 3 years after it was closed. What expires earlier stands under [Personal data](../modules/accounts/users.md#personal-data) and in [Where data lives](../operations/data-and-backups.md#where-data-lives) | run the removal a day early |
| I-14 | A card is charged only by a request of the payer, or by the renewal they agreed to, at most once for each | send the request and the provider's message twice; ask as another administrator |
| I-15 | A platform administrator without open access sees nothing of an organisation, and every use of an access is listed | I-01 with a platform administrator; end the access while they read |
| I-16 | The same files, uploaded at the same moments, and the same decisions give the same statement, in whatever order the files are read between two decisions | read the files in every order and compare |
| I-17 | No account exists without the stored consent of its person, and no card is charged for a payer who has not accepted an offer | sign up, accept an invitation and pay with the field left out |
