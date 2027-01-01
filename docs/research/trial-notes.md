# Notes from building the pilot

Summary: what a session was missing when it built the whole month from the new specification alone, which of its guesses were wrong, and what that says about writing the rest this way.
Read this when: you write the next area of the specification, or change how it is written.

## The answer

1. **Yes, the rest can be written this way.** From four documents one session built the way from the file to the sent journal and the correction. All 4 254 values compared with `tools/reference/expected/` are the same.
2. Of 44 notes 27 are fine: where the text was silent, nothing was lost. Silence is not the risk.
3. **The risk is the rule that sounds complete.** Eight holes are in fixed things, and all eight sit inside a sentence that is there: "3 %" without saying of what, "every value" where two are differences, "each sum" without naming the sums. Four of my guesses were wrong.
4. None showed on reading. Five came out in an expected file, in the browser or on the printed page, three while I was coding. The pilot is firm where the reference has a case, and has holes where it has none.
5. **To change first: a rule is finished when a case in `tools/reference/` would fail on the likeliest wrong reading.** Two lines that the script prints on the second sheet stood in no document and in no case.
6. **To change second: "Good when" needs somebody who can say so.** All eight measures of the pilot need another person, so none was measured. Give each one a second, smaller test that a session can run.
7. The pictures were the weakest source: they show two rules that no longer hold and lack the three things D-41 added. Redraw them before the feature, not after.
8. Little was unused: four places. Five of the seventeen invariants belong to areas that don't exist yet, and every feature reads them.
9. Not proven: that a page is good for its job. No keeper has used it. The owner's first two remarks are [below](#what-the-owner-said); one of them overturned a verdict of mine.
10. Not a clean test either: the builder had read `CLAUDE.md`, which tells much of the story, and saw parts of the expected files before the second sheet was written.

## Harm: the spec needs a rule

"Wrong" means that my guess was wrong, "luck" that it could have been. The text was changed for all eight in the pull request that brought these notes, and the script for H2; `form_november_corrected.json` is its new case.

| | Missing | What I chose, and how it came out |
| --- | --- | --- |
| H1, wrong | `heat_mismatch`: 3 % of what? | Of the computed heat. The reference takes the metered one. With V1 and V2 exchanged my check asked on 20 days, the reference on 14. Only `heat_check.json` showed it |
| H2, wrong | "What changed" on the second sheet: which quantities, which sums, in which order | Q, V1, V2, М1, М2, t1, t2, Тш, seen in the expected file and not in the text, whose "order of the paper" says otherwise. For a changed opening or settlement I made up lines; the script has others, in another place, and no case shows them. The script's `За период` also leaves out the settlement, the paper's row of that name has it |
| H3, luck | An estimated day: is dt a mean, or the difference of two means? | "The mean is taken for every value" gives 9.53. The paper would then say 75.84 − 66.30 = 9.53. The expected file has 9.54 |
| H4, wrong | A day of a closed period: whose origin does the panel show? | The value was the frozen one, 2.81, and the sentence below it named the file that says 2.79. Seen only in the browser |
| H5, luck | A check that asks about a day outside the period, which enters it through the settlement or an estimate | The settlement: it holds the period open. An estimate: overlooked, the app still closes. A typed 33.90 would go into November's line unasked |
| H6, luck | The period before is closed, but has to be closed anew: may this one be closed? | No. The table speaks only of a corrected journal that is not sent |
| H7, luck | How many decimals a typed value may have | Two. With three the printed days no longer give the printed sum |
| H8, wrong | The decimal sign on the form | `0.00` as the number format. The PDF is made on a system that isn't Russian and said `2.76`, the second sheet beside it `2,75`. `[$-419]0.00` gives the comma in both files |

## Poor: the page works and does its job badly

| | What | What was too weak |
| --- | --- | --- |
| P1 | Nothing on the period's page helps to see "whether the figures can be right". The checks find a copied day and a wrong digit in heat or volume. For the rest one reads 341 numbers | **The research.** It says how people check a table, not what to put there for them. Nothing in the text to change until somebody has watched a keeper |
| P2 | On 23 November the page offers to close with an estimate for a day that is not over, although the journal is due on the 26th and the real reading comes tomorrow | **The goal.** The text says from when the meter has the day, but not to hold that against the due day. Now it does |
| P3 | Eight "Good when", none checked: ten seconds, a minute, nine of ten slips, an inspector with a calculator | **The measure.** See [the answer](#the-answer), 6 |
| P4 | The line for October, the heat per day and the three ways for missing days look as I thought best. The picture of a correction shows the case that D-41 abolished | **The pictures.** Work for `/screens` |

## Fine: the spec stays as it is

- **The day.** The journey needs 24 October and 23 November; a day to set by hand. Every test of this product needs one.
- **The same file after another one:** nothing changes, it leads to the first. One that waited is read again.
- **Today** counts as missing until a file has it, so a new month begins with one estimated day. The page says nothing about it.
- **A changed reading of a day that a line has settled already:** the period with the line is corrected.
- **A typed day and later a file with the same values:** no correction, though the closed paper says `вручную`.
- **Several open periods:** the line stands in the earliest and moves on once that one is closed.
- **"Sent" taken back when a corrected journal exists:** refused.
- **The day on which a correction "arose":** of the upload, of the typing, or of closing the period before anew.
- **Closing anew when only an estimate was replaced:** offered while nothing was sent and the next month is open.
- **Reading the file:** UTF-8 or Windows-1251; comma, semicolon or tab; decimal comma or point. The older documents say the same, the new one links to none of them.
- **Lines before the opening day** are not bad and not taken, also when they are broken.
- **The same values typed as those that count:** refused with a word.
- **An estimate from one day:** `как за 21.10.2026`, where the script would say `среднее за`.
- **"An earlier end"** may also be a later one, as in the picture; the limits follow from 1 to 34 days.
- **More than an hour lost, more than 15 days missing:** a sentence, no way out yet.
- **Heat per day:** over the days that have heat, without the settlement.
- **A corrected journal's due day:** the page doesn't name one.
- **The label in R58** doesn't fit two columns: smaller letters. **Row 50** as high as its neighbours still leaves the form on one page.
- **`Эльф - 03` or `Эльф-03`, commas in the address, the formula as text:** as the text prints them.
- **What the menu has,** which files are listed how, what a notice says, where a day opens: free, and nobody missed it.
- **Neighbouring days** stand under each field while one types, not in a table of their own.
- **A corrected period explains itself by day** ("in the file, line 4, another value: −0.02"), before the table with "было, стало, разница".
- **No events between modules, no outbox, no generated API, one Go package:** because everything about an open period is computed each time, no part had news for another. Fine for a trial of one building. It is worth a look before the first feature builds the outbox of ADR-0002.
- **A wrong but unanswered reading feeds the estimates beside it.** They change when it is corrected.
- **A typed day is offered the good values of its broken line.** A rule since the owner's first remark.
- **Numbers beside each other** in the table: at 1 100 pixels eleven columns fit only with 14-pixel letters.
- **Contract data** can be filled in from the period; a journal that is made already doesn't change.

## Unused: what never changed what I did

| Where | What | Proposal |
| --- | --- | --- |
| [Numbers](../spec/numbers.md#days-without-readings) | the table of how far an estimate misses, and the sentence that the way is a setting of the form | out; [the research](readings-quality.md#estimating-a-missing-day) has a better test, of every gap, and [the evidence](../discovery/evidence.md#three-ways-to-estimate-the-last-days) this one |
| [Numbers](../spec/numbers.md) | "Proof against the old journal" | out; the map links to the comparison |
| [A month](../spec/journal/month.md#reading-the-file) | "Errors arise on the way from the meter, not in it …" | out |
| [The printed journal](../spec/journal/printed-journal.md) | whether row 50 leaves everything on one page | out: it does |
| [What always holds](../spec/invariants.md) | I-08, I-13, I-14, I-15, I-17 | stay until their areas are written, then move there |

## The figures

`python tests/trial/compare.py` on the branch `spike/pilot-trial`, against the running app:

```text
ok   october: 283 values
ok   form_october: 282 values
ok   readings_export: 204 values
ok   november: 483 values
ok   form_november: 457 values
ok   november: 483 values
ok   october_corrected: 281 values
ok   form_october_corrected: 287 values
ok   november_after_corrected: 464 values
ok   october_remade: 281 values
ok   november_after_remade: 464 values
     the gap inside: ['2.6', '2.6'] 48.08 Gcal, expected 2.60 twice
ok   october_gap_inside: 285 values

All the same.
```

Every figure was right in the first run. That was not only the text: H2 and H3 had been seen in the expected files before. `heat_check.json` was compared last and showed H1.

## The two journeys, as the keeper

October and November went through in Chrome, from the file to "sent" and "accepted", without help. Where I hesitated:

| Where | Why | Since then |
| --- | --- | --- |
| November, opened on 24 October | it said that readings were missing for today, one minute after October was sent | says nothing until there is a file |
| October is sent, and now? | "следующий период", which one? | names November |
| 23 November | close now or wait? The page knows and doesn't say (P2) | open |
| "Перерасчёт +0,09" | do I have to do something? | "Делать ничего не нужно" |
| A day opened from a link | the panel lay below the edge of the window | scrolls there |
| The table at 1 100 pixels | the heat, the last column, was cut off | fits |
| Correction due on 24 November | "hand in by 26.10.2026" | no date |

## What real people do

`python tests/trial/cases.py` tries 28 cases; all hold.

| Done | What happened |
| --- | --- |
| the same file twice, and six times at once | one file, nothing changes, one is led to it |
| a file of another meter, named after ours | waits, nothing taken, the reason names both numbers |
| three broken lines | 31 days taken; the three named with line, place and value; each can be typed with its good values filled in |
| 22 October typed, then a file with another value | the typed one counts, October stays open, both stand side by side |
| the page left the moment "Закрыть" was pressed | closed, and the journal was ready on return |
| closing five times at once; with old figures | one journal; refused |
| October sent, then corrected | the sent files are the same bytes |

## What the owner said

On 30 December 2026, after trying the app:

1. **The reader is too strict.** A line whose format it doesn't like is thrown away; it should work harder to find the right value. I had put reading the file under "Fine", and that was wrong: the text said "no number", and I built the narrowest thing that satisfies it. Tried afterwards with one untidy line between two good ones, the app loses the day for `1 292.3`, `2.81 Гкал`, `'2.81`, `24:00`, `2026-10-21`, `10/21/26` and Excel's day number, and calls a line `Итого` bad. For a title with a space too many, a Cyrillic `Т` in `T1_под` or a line of text above the titles it refuses the whole file. The rule is now in [Numbers](../spec/numbers.md#from-a-cell-to-a-value), its case is `export_messy.csv`; a throwaway reader written from the rule alone got all 204 values right. The app was not changed.
2. **The screens should be drawn anew once the text and its rules for pages are.** That agrees with P4. That comes before the first feature with a page: no feature is built from a picture older than its text.

## How it was read

The map, the four new documents, what they link to, `docs/design/` and `docs/adr/`. Beyond that, for versions and folders, `docs/spec/development/repository.md`, and `.claude/rules/backend.md`, which the tools showed. The method, the prompts except this one, and the older documents by module were read after the app was finished. No keeper and no supplier has seen any of it.
