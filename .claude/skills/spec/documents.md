# The documents of the specification

`docs/spec/README.md` is the contents page. A topic is a folder, and a document one thing somebody gets done in it, or one set of rules that several documents share. `tools/kit/check.py` holds the same list: whoever adds, renames, moves or drops a document changes both, on a `kit/` branch, and the contents page with them.

- `journal/`: from the meter's file to the accepted journal
- `meters/`: other devices, other forms
- `customers/`: people, companies, buildings, money
- `pages/`: what holds on every page
- `operations/`: keeping it running
- `system/`: how the parts work together
- `development/`: how we work

Three stand above the folders because everything uses them: `overview`, `invariants`, `numbers`.

## What the product must do, in building order (D-50)

1. **`journal/month`**: a month, from the export to the sent journal. Everything else hangs on this journey. Beside it, `journal/corrections`: readings that arrive after sending, as a line in the next journal or a corrected one.
2. **`numbers`** (shared rules): how readings become reported numbers: what a day is, which value counts, estimates, lost hours, mass, rounding, totals and the carry-over. Beside it, `journal/comparison`: why our figures differ from the customer's old journal, written by a script.
3. **`journal/printed-journal`** (shared rules): what the supplier reads, cell by cell, with its marks and the second sheet.
4. **`invariants`** (shared rules): what always holds and what must never happen, in one short table that every feature reads.
5. **`customers/access`**: who may see and do what, support's access and its trace, the record of changes, a building that changes hands. Beside it, `customers/signing-in`: passwords, links, sessions, the second factor; and `customers/new-administrator`: how a company gets a new one when the only one is gone.
6. **`pages/working-pages`** (shared rules): what holds on every page for signed-in people: how it speaks, what is never lost, keyboard, phone, motion. Beside it, `pages/journeys-and-pages`: the six journeys that count, drawn from page to page, and every page with its address and the question it answers.
7. **`journal/hard-months`**: the meter stood still, failed, contradicts itself, or was missing for more than 15 days. Beside it, `journal/period-days`: closing day, moving an end, splitting, a meter that is replaced or reset.
8. **`meters/models-and-forms`**: a second meter model or a second journal form, without a release. Beside it, `meters/kinds-of-metering`: open systems, running totals, meters read by hand.
9. **`journal/many-buildings`**: the round of someone with 50 buildings: what needs them first, many files at once, closing several. Beside it, `journal/notifications`: messages, the mail of the morning, the reminder.
10. **`customers/first-day`**: from sign-up to the first journal. Beside it, `customers/buildings-and-meters`: correcting what was typed, verification dates, contract data, old journals, archiving.
11. **`customers/subscription`**: what is counted, the trial, terms, what lapsing stops. Beside it, `customers/paying`: prices, card, renewal, invoice; and `customers/leaving`: money back, taking everything out, closing an organisation, removing an account.
12. **`pages/public-site`**: the pages for people without an account: addresses, the first page, being found, look and weight. Beside it, `pages/public-content`: what they may claim, the articles, where their figures come from.
13. **`operations/running`**: service targets, alarms, releases, the daily check. Beside it, `operations/recovery`: backups, the rehearsal, a lost server, a leak; `operations/installation`: servers, limits, mail, settings, the test server; and `operations/launch`: what has to be true before real people come in.

## What the product is for, and how it is built

- `overview`: the problem, who uses it, the principles that decide between two good answers, what is left out.
- `system/`: `architecture`, the modules and how they meet; `data-model`, the main records, what never changes, the states of a file, a period and a journal; `api`, what every request shares and the few whose behaviour is fixed; `frontend`, what belongs where in the browser, where state lives, how pages read, save and fail; `targets`, every speed, size and time on one page; `scenarios`, the situations the architecture is judged by.
- `development/`: `repository`, `testing`, `test-cases`, `git-and-ci`.

If a document outgrows 3 000 words, split it by topic into a second one in the same folder.
