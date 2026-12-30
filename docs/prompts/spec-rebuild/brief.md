# What every session of the rebuild needs to know

## The goal

We are rewriting the specification in `docs/spec/` so that sessions which build from it, with nobody to ask, produce a good working app. "Good" means that a journal keeper with 50 buildings finishes the month sooner than in Excel, and can explain every number on the paper.

The present text fails at this in two ways, and they have one cause.

- **Too much.** It has 62 documents and about 86,000 words. It fixes which millisecond a table row fades and what the Esc key does while requests run. A builder loses the rules that matter among the ones that don't.
- **Too little.** `metering`, `ingestion`, `periods`, `journals` and `interface` link to no outside source. So nobody noticed, for example, that decree 1034 treats a meter with an expired verification (поверка) like one that has failed: our documents never mention verification. Nothing says what to build first, or how a page is known to be good.

The cause is the way it was written. The rule was that every sentence settles something the builder would otherwise guess, and a reviewer listed every possible guess. Text was only ever added, always from our own heads.

## Three kinds of choice

Sort each choice before you write about it. This is the main tool against both faults.

| Kind | What belongs here | What the spec says |
| --- | --- | --- |
| **Fixed** | a reported number, stored data, who may see what, the law, money, a contract between modules, what the supplier or customer reads | the exact rule, its source, an example with real numbers |
| **Aimed** | how a page or a flow works | who does what and why, what must be true at the end, how one sees that it is good, and the research behind it |
| **Free** | anything a capable engineer or designer settles as well as we would | nothing |

Test for a sentence: would a capable builder who knows the goal and has read the linked sources do harm without it? If not, leave it out. The reverse counts as much: a missing rule about a number, a law or a user's task is a worse fault than ten sentences too many. Shorter is the result, not the aim.

## What stays valid

- `docs/discovery/decisions.md` stands. Rows with the status `decided` are the owner's word. If research speaks against one, report it for step 3 and don't write around it.
- The numbers in `tools/reference/expected/` and the findings in `docs/discovery/evidence.md`.
- The approved design in `docs/design/`, the ADRs and the glossary.
- The old text is a source, not a template. Much in it is right and was hard to find out, above all the calculation, the closing rules and the edge cases taken from real files. Carry that over. Git keeps the rest.

## How to work

- Say in a sentence or two what you are about to do, then do it. Give a short update when you find something that changes the picture.
- Work it out yourself. The owner doesn't want reviewer agents started, also where a skill of this repository asks for them.
- Settle small things and name them in the pull request. Questions about numbers, stored data, access, the API contract or price go to the owner.
- Say what you have not verified, and don't round "probably" up to "is".
- The branch is given in each prompt. `tools/kit/protected.json` says what it may change. `make verify` passes before you push.
- End with the pull request, what the owner should look at first, and the line to type next from [README.md](README.md).
