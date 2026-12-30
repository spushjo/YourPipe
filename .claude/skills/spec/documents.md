# The areas of the specification, in building order

An area is something a user gets done, or a set of rules that several areas share. Each is one document directly in `docs/spec/`, named as below. The order is our proposal until a decision in `docs/discovery/decisions.md` settles it. What each area takes over from the documents in folders is in `docs/research/spec-method.md`, under "Verdicts".

1. **`month`**: A month, from the export to the sent journal, and the correction when readings arrive after sending. One organisation, one user, one building. Everything else hangs on this journey, so it is written and tried out first.
2. **`numbers`** (shared rules): how readings become reported numbers: what a day is, which value counts, estimates, lost hours, mass, rounding, totals and the carry-over. Begun with `month`, as far as that journey needs it; `hard-months` adds the rest.
3. **`printed-journal`** (shared rules): what the supplier reads, cell by cell, with its marks and the second sheet. Begun with `month`.
4. **`invariants`** (shared rules): what always holds and what must never happen, in one short table that every feature reads: what is kept as received, what is frozen, a repeat, two people at once, another organisation's data. Begun with `month`.
5. **`access`**: signing in, who may see and do what, support's access and its trace, the record of changes. Before a second organisation has data here.
6. **`working-pages`** (shared rules): what holds on every page for signed-in people: how it speaks, what is never lost, keyboard, phone, motion.
7. **`hard-months`**: the meter stood still, was replaced or reset, contradicts itself, or was missing for more than 15 days; a period that is moved or split.
8. **`many-buildings`**: the round of someone with 50 buildings: what needs them first, many files at once, closing several, and what the product tells them unasked.
9. **`first-day`**: from sign-up to the first journal: consent, organisation, buildings, meters with opening readings, contract data, old journals.
10. **`new-meter`**: a second meter model or a second journal form, without a release.
11. **`paying-and-leaving`**: trial, subscription, card and invoice, what lapsing stops; taking everything out, closing an organisation, removing an account.
12. **`public-site`**: the pages for people without an account. Approved and drawn, so only what the pictures can't show.
13. **`operations`**: running it: environments, releases, backups, limits, what wakes a person up.

If an area outgrows 3 000 words, split it by topic into a second document beside it.

What the product is for, who uses it, its principles and what it leaves out open the map, `docs/spec/README.md`, together with two sentences on each area. So whoever builds the first one knows what is still to come.

`docs/spec/system/architecture.md` and `docs/spec/development/` stay where they are and are shortened at the end: they say how we build, and the skills point to them. Every other document in a folder is from before the rebuild and goes when an area has taken over what must survive.
