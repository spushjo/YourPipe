# Corrections after sending

Summary: what happens when readings arrive after a journal was sent: an estimate becomes a line in the next journal, anything else a corrected journal.
Read this when: you change a value of a closed period, settle an estimate, or make a corrected journal.
Status: waiting for Q-24

## Purpose

**The problem.** October goes out with two estimated days, and a month later the meter's file brings the real ones, 0.09 Gcal more. By hand nobody looks back: none of the old journals' estimated days was settled in the journal after ([measures](../operations/launch.md#whether-it-succeeds)).

**Whose job.** The journal keeper's, after the journal is out. It is done when both months together are right, and nobody had to sign October twice for a tenth of a gigacalorie.

[A month](month.md) has the journey these rules belong to, [Numbers](../numbers.md#settling-an-estimate) the formula.

## Out of scope

| What | Where it comes |
| --- | --- |
| How the difference is computed | [Numbers](../numbers.md#settling-an-estimate) |
| Causes of lost hours and supplier's figures that become known late | [Hard months](hard-months.md#causes-and-figures-known-after-closing) |
| What the corrected paper says | [The printed journal](printed-journal.md#what-changed) |

## Readings that arrive after sending

The estimate missed by 0.09 Gcal, and nobody should sign October twice for that. [The trade settles it like this](../../research/people-and-alternatives.md#the-last-days-of-the-month).

- `CORR-01` **What was sent must never change** (D-25).
- `CORR-02` **A real reading in place of an estimate must become a line in the next journal of the same meter** (D-41, a default until a supplier answers Q-24). It needs no action and holds nothing up. The next period opens with the reading the sent journal closed with.

<!-- BEGIN GENERATED: settled -->
| 22 and 23 October 2026 | Heat, Gcal | Supply, m³ | Return, m³ | Supply, t | Return, t |
| --- | --- | --- | --- | --- | --- |
| estimated, in October's journal | 5.50 | 589.66 | 587.26 | 574.54 | 575.42 |
| measured, from November's file | 5.59 | 539.50 | 539.60 | 526.19 | 529.51 |
| difference, in November's journal | +0.09 | −50.16 | −47.66 | −48.35 | −45.91 |
| November's own 31 days | 93.04 | 6 167.43 | 6 107.43 | 6 005.09 | 5 999.03 |
| **November in all** | **93.13** | **6 117.27** | **6 059.77** | **5 956.74** | **5 953.12** |
<!-- END GENERATED -->

- `CORR-03` Each estimated day must be settled exactly once, in the first period closed after its reading came. If only the 22nd arrives, November settles the 22nd and December the 23rd. If November is closed already, December settles both.
- `CORR-04` **Anything else that changes a printed number of a closed period must lead to a corrected journal** (D-25): a later file or a person gives another value for a day that was read. The same value from another file changes nothing, and neither does another status code.
- `CORR-05` The keeper must see what changes before they close the period anew. If its journal was sent, the new one stands beside it as "Исправленный журнал № 1". If not, it takes the old one's place and uses up no number, so the supplier never misses one (our choice).
- `CORR-06` **A period closed anew must be made from everything known by then**, real readings of its estimated days included, and the next journal has no line for it (our choice: one paper for a month must not hold an estimate beside a correction). If later periods were closed already, each whose figures change is closed anew too, the oldest first.
- `CORR-07` If only an estimate was replaced and October has not been handed over yet, the keeper may close it anew, or leave it to November's line. Both months together are the same:

<!-- BEGIN GENERATED: three-ways -->
| Case | October, Gcal | closes at | Line in November | November, Gcal | closes at | Both months |
| --- | --- | --- | --- | --- | --- | --- |
| October was sent with the estimate | 48.00 | 194.22 | +0.09 | 93.13 | 287.35 | 141.13 |
| October was closed, not sent, and closed anew | 48.09 | 194.31 | no line | 93.04 | 287.35 | 141.13 |
| Made up: the file also has 2.79 instead of 2.81 on 21 October, so October is corrected | 48.07 | 194.29 | no line | 93.04 | 287.33 | 141.11 |
<!-- END GENERATED -->

## Must never happen

- `CORR-08` A day is settled both in a line and in a corrected journal.
- `CORR-09` A sent file is replaced.
- `CORR-10` A closed period changes and nobody is told.

## Pages

### A closed period that needs correcting

**Job:** understand what changed and answer for it. "Было", "стало" and the difference for each day and total that changed, the sum first.

**Pictures:** [readings changed after sending](../../design/screens/period/period-correction.png), with the made-up case [above](#readings-that-arrive-after-sending); [not sent yet](../../design/screens/period/period-remake.png).

## Good when

- The keeper answers "why is it more?" from the first screen, and the supplier from the second sheet.

## Build order

Parts 4 and 6 of [A month](month.md#build-order).

## Open questions

- Whether a supplier takes the line in the next journal (Q-24). If not, `CORR-02` goes and D-25 applies to estimates too: nearly every month would have a corrected journal.
