# Rebuilding the specification

Six prompts that replace the 86,000-word specification with a shorter one that rests on research. Each step is a session of its own. Type `/clear`, then the line from the table. Merge a step's pull request before you start the next.

| Step | Type this | You get | What you do |
| --- | --- | --- | --- |
| 1 | `Do docs/prompts/spec-rebuild/1-method.md` | how our specs are written from now on, and a verdict on each present document | read the before-and-after example; merge if you would rather build from the second |
| 2 | `Do docs/prompts/spec-rebuild/2-research.md, theme: metering-rules` | findings with sources, and what each changes | read the findings marked "for the owner" |
| | the same with `people-and-alternatives`, `working-pages`, `readings-quality` | | |
| 3 | `/discover docs/prompts/spec-rebuild/3-decide.md` | the research turned into decisions | answer the questions |
| 4 | `Do docs/prompts/spec-rebuild/4-pilot.md` | the new spec for one journey: from the meter's file to the sent journal | read it in full; it is short |
| 5 | `Do docs/prompts/spec-rebuild/5-trial.md` | a throwaway app built from that text alone, and a list of what the text got wrong | use the app for ten minutes with the sample file |
| 6 | `Do docs/prompts/spec-rebuild/6-rest.md, area: <name>` | the rest, one area a session | merge each |
| 7 | `/screens` and the pages of an area, for example `/screens the period, a day, a file and a correction, from docs/spec/month.md` | the approved pictures drawn anew from the new text | judge the look; merge |

Step 7 comes after `working-pages` is merged, because that area holds the rules for every page: first for the pages of `month`, then after each area that has pages. The parts and the look of `docs/design/` stay; what a page shows and in which order is taken from its job, not from the old picture. No feature is built from a picture older than its text.

Before step 6 reaches accounts and operations, run step 2 for `accounts-and-law` and `running-it`, then step 3 again.

Step 5 decides whether the method works. If the trial app is poor, change the method before you spend sessions on the rest.

`brief.md` holds what all six share, so a correction there reaches every later step. The last session of step 6 deletes this folder.
