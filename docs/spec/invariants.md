# What always holds

Summary: the rules no feature may break, whatever else it does, and what happens on a repeat, with two people at once, and with another organisation's data.
Read this when: you build anything that stores, changes or shows data. Every feature reads this.
Status: settled

## Purpose

No step of a journey mentions these rules, and [that is where generated code fails most](../research/spec-method.md#1-how-much-a-spec-settles). Each has a test that breaks the rule on purpose and must fail; it carries the number in its name. Rules without a source are our choice. A number that is missing here stands in its area: I-15 in [Access](customers/access.md#support-access).

## Invariants

| No. | Always true | The test that would break it |
| --- | --- | --- |
| I-01 | A user reads and changes only what belongs to an organisation they are a member of (D-01), and [support](customers/access.md#support-access) reads only while access is open. Of a building that was [handed over](customers/access.md#handing-over-a-building) the old one reads what it had. An id of another one is answered like one that doesn't exist | every request, event and download with ids of another organisation, also with the filters gone |
| I-02 | A sent journal, its files and its figures stay byte for byte what they were (D-25) | new readings, a new form, new rules, a new address: compare the files; try to change and delete them as the program |
| I-03 | Every day of a closed period has exactly one origin, and the paper marks each day that is not a file's reading | a period with a read, a typed, an estimated, a spread and a missing day; compare marks and origins |
| I-04 | Closing reading = opening reading + the sum of the days + the settlement of earlier estimates; the next period of the meter opens with it | October and November in all three ways of [the table](journal/corrections.md#readings-that-arrive-after-sending) |
| I-05 | Every day after a meter's opening day lies in exactly one period or in one visible gap between two meters | move an end, split, replace, reset, change the closing day, in every order; count the days |
| I-06 | An estimate is made only from [full days](numbers.md#days-without-readings) of the same meter with real readings, never from an estimate | a gap beside an idle day, beside an estimate, beside another meter's day |
| I-07 | Every value that counts, and every one it replaced, names its file and line, or its person, moment and reason | import, correct, import again; ask for the origin of each |
| I-08 | Used units never exceed the paid number because of something added | two hundred additions at once at the limit |
| I-09 | One new fact changes the figures once, however often its news arrives: one settlement or one corrected journal, never both. A change that was undone leaves nothing | the same file twice, the process killed between two steps, a day changed and changed back |
| I-10 | No period is closed while something [keeps it open](journal/month.md#what-keeps-a-period-open) | for each row of that table, and each question of a [hard month](journal/hard-months.md), a period with exactly this one missing |
| I-11 | A mean counts only days with real or typed readings on which water flowed (D-34) | June 2026 with its idle days and October with its estimated ones, against `tools/reference/expected/` |
| I-12 | A file is taken whole or not at all | kill the process in the middle of a file of 1 000 days |
| I-13 | No reading, file, closed period, journal or record of an organisation is deleted before 3 years after it was closed (D-24), nor while another organisation may still read it (D-29) | run the removal a day early |
| I-14 | A card is charged only by a request of the payer, or by the renewal they agreed to, once for each | send the request and the bank's message twice; ask as another administrator |
| I-16 | The same files, uploaded in the same order, and the same decisions give the same figures, in whatever order the program reads the files | read them in every order |
| I-17 | No account exists without the stored [consent](customers/first-day.md#consent-and-offer) of its person, no organisation without an accepted offer (D-53), and no card is charged for a payer who hasn't accepted one | sign up, create an organisation and pay with the field left out |

## What is stored how

| | What |
| --- | --- |
| As received, never changed | the file; every value of every line that was taken, with file and line; status codes; every typed value with person, moment and reason; opening readings |
| Computed each time | which value counts, checks, estimates, masses, sums, means and settlement of an open period; what a closed period's correction would be |
| Frozen when a period is closed | every day with its values and origin, sums, means, settlement, and which version of the rules made them |
| Frozen when a journal is made | names, address, meter, contract data, the form's version, both files |

A closed period that is closed anew gets a further version; the one before stays. A new way of computing or rounding never casts doubt on what was closed: what is compared with today are the readings, not the results.

## A repeat

A connection can break after the work was done, so everything may be sent twice.

- `INV-01` A request that makes something must carry an id from the sender. The second time it answers with what exists.
- `INV-02` A request that sets something must have the same result the second time.
- `INV-03` A taken id that belongs to something else must be answered like one that doesn't exist, and nothing changes.
- `INV-04` News between modules may come twice, late, or after its opposite. It must say that something changed, never what holds now; whoever hears it looks.

## Two at once

- `INV-05` Nobody may overwrite what they haven't seen. Whoever types or chooses for a day that got another value meanwhile, or closes a period whose figures moved, is refused and shown the new state.
- `INV-06` Two who close the same period with the same figures must get one closed period and one journal.
- `INV-07` For contract data, a building or a cause the last one counts, and only the fields somebody really changed are written. The record shows both.
- `INV-08` A reading that arrives while its period is being closed must be either in it or found right afterwards, never lost.

## Data of others

- `INV-09` Every table that holds something of a customer must belong to an organisation, from the first migration on, although the first journey has only one ([ADR-0007](../adr/0007-users-and-organisations.md)).
- `INV-10` Two organisations may have the same serial number or send the same file. Neither may learn of the other.
- `INV-11` A count, an error text or a log line must never tell anything about another organisation. What a file or a person says about a building must never go into the log.
