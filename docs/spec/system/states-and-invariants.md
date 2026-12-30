# States

Summary: the states of what the month does not cover, and who moves it from one to the next. What always holds is in [invariants](../invariants.md).
Read this when: you write an area that changes one of these things.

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
| device profile, journal template | `draft` → `published`, by a platform administrator; → `replaced`, by the next version; → `withdrawn`, by a platform administrator | published: a version never changes again. Withdrawn: it doesn't return, and neither does the version before it; a new one can be made |
| mail | `waiting` → `sent`, or `failed` after the last attempt | sent, failed |
| full download | `received` → `ready`, or `failed` if a module failed eight times; then its files are deleted after 7 days, and the row after 30 | both |
