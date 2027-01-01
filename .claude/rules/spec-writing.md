---
paths:
  - "docs/spec/**"
  - "docs/adr/**"
---

# Writing spec documents and ADRs

A capable session builds from this text. It knows the goal, opens the links, and settles well what nobody told it. So write down what it would get wrong with harm, and stop there: every further sentence hides one that counts, and goes stale. Sort each choice first.

- **Fixed**: a reported number, stored data, who may see what, law, money, the contract between modules, what a supplier or customer reads. Give the exact rule, the reason, the source (`D-NN`, `E-NN`, a law's point, a finding in `docs/research/`) and an example with real numbers. Say what must never happen, and what a missing, late, repeated or contradicting input does, because builders guess those wrong most. A rule you chose yourself says so.
- **Aimed**: how a page or a flow works. Say whose job it is, what is true at the end, how one sees by using it that it is good, and which approved picture shows it.
- **Free**: everything else, such as keys, timings, tables, requests and most wording. Write nothing about it, not even that it is free.

<example>
Before: "… The overview and the blockers use `outdated_since`, which `periods.settle` brings up to date within seconds. … No figure turns into the other."

After: "What was sent never changes; the corrected journal stands beside it (D-25). October 2026: 48.19 → 48.09 Gcal (E-02). Good when: the keeper uploads November's file and is led to October, without having to remember it."
</example>

## Form

- A document lies in the folder of its topic, stands in `.claude/skills/spec/documents.md`, and is on the contents page. It starts with a title, `Summary:` and `Read this when:`, each on its own line. `docs/spec/README.md` tells readers how to read one; keep to it.
- What says what the product must do has these parts in this order, and `make spec-check` refuses another. A part with nothing to say is left out, except the first:
  1. `Status: settled`, or `Status: waiting for Q-NN, …` with every open question the text cites;
  2. **Purpose**: the problem, whose job it is, when it is done. Two or three short paragraphs;
  3. **Out of scope**: what a reader would look for here, and where it comes instead;
  4. the rules, under headings that name a topic, each with its example;
  5. **Must never happen**, **Pages** (job, what must be visible, pictures), **Good when**, **Build order**, **Open questions**.
- **A binding rule stands apart from its explanation and has a number**: ``- `MONTH-10` **A period must be closed with …** ``. Use `must` and `must never` for what leaves no choice, `should` for what may be left with a reason, `may` for a freedom. A table can hold rules without numbers, if each row is one.
- **A number is an address.** A new rule takes the next free one of its document, wherever it stands. A rule that goes takes its number with it; none is moved, renumbered or used again, because tests, reviews and pull requests name it. More numbers are no aim: a sentence that nobody would test or cite needs none.
- At most 3 000 words. A feature names at most 6 000 altogether, so give what is read apart a heading of its own. A document that needs a second summary is two topics.
- A new invariant, and a new "Good when", gets its row in `docs/spec/development/test-cases.md`; `make spec-check` asks for it.
- A fact has one home; elsewhere, link to its heading. A heading names what a reader looks for and stays once merged, because features link to it.
- A technical target, such as a speed or a size, gets its row in `docs/spec/system/targets.md`, a record with a new state its place in `data-model.md`, and a new page its row in `docs/spec/pages/journeys-and-pages.md`.
- Numbers come from `tools/reference/`, between `<!-- BEGIN GENERATED: name -->` and `<!-- END GENERATED -->`, never typed.
- A rule that rests on a default decision cites it under the same heading: that is how it is found when the answer changes.
- Names come from `docs/discovery/glossary.md`; add a new one there. `D-02` and `I-05` are never used again for something else, like the numbers of rules.
- An ADR has `Status: Proposed`, `Accepted` or `Superseded by ADR-NNNN`, then context, decision, alternatives, consequences. An accepted one is superseded, not rewritten.

Before you hand it over, read it once only to remove, and once only for what is missing.
