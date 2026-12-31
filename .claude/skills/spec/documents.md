# The documents of the specification

An area is something a user gets done, or a set of rules that several areas share. Each is one document directly in `docs/spec/`, named as below, and some have a second beside them. They are built in this order (D-50). `tools/kit/check.py` holds the same list: whoever adds, renames or drops a document changes both, on a `kit/` branch, and the map `docs/spec/README.md` with them.

1. **`month`**: a month, from the export to the sent journal, and the correction when readings arrive after sending. Everything else hangs on this journey.
2. **`numbers`** (shared rules): how readings become reported numbers: what a day is, which value counts, estimates, lost hours, mass, rounding, totals and the carry-over. Beside it, `comparison`: why our figures differ from the customer's old journal, written by a script.
3. **`printed-journal`** (shared rules): what the supplier reads, cell by cell, with its marks and the second sheet.
4. **`invariants`** (shared rules): what always holds and what must never happen, in one short table that every feature reads.
5. **`access`**: signing in, who may see and do what, support's access and its trace, the record of changes. Beside it, `no-administrator`: how a company gets a new one when the only one is gone.
6. **`working-pages`** (shared rules): what holds on every page for signed-in people: how it speaks, what is never lost, keyboard, phone, motion.
7. **`hard-months`**: the meter stood still, was replaced or reset, contradicts itself, or was missing for more than 15 days; a period that is moved or split.
8. **`new-meter`**: a second meter model or a second journal form, without a release. Beside it, `other-meters`: open systems, running totals, meters read by hand.
9. **`many-buildings`**: the round of someone with 50 buildings: what needs them first, many files at once, closing several. Beside it, `told-unasked`: messages, the mail of the morning, the reminder.
10. **`first-day`**: from sign-up to the first journal. Beside it, `buildings-and-meters`: correcting what was typed, verification dates, contract data, old journals, archiving.
11. **`paying-and-leaving`**: trial, subscription, card and invoice, what lapsing stops. Beside it, `leaving`: money back, taking everything out, closing an organisation, removing an account.
12. **`public-site`**: the pages for people without an account. Approved and drawn, so only what the pictures can't show.
13. **`operations`**: keeping it running: releases, backups, what wakes a person up. Beside it, `installation`: servers, limits, mail, settings, the test server; and `launch`: what has to be true before real people come in.

Two folders say how we build, and no other document goes into a folder: `system/` has the architecture and the scenarios it is judged by, `development/` the repository, Git and CI, testing and the test cases.

If a document outgrows 3 000 words, split it by topic into a second one beside it. What the product is for, who uses it, its principles and what it leaves out stand on the map.
