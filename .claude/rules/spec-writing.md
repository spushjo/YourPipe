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

- A document lies directly in `docs/spec/`, is an area of `.claude/skills/spec/documents.md` or stands there beside one, and is on the map. Only what says how we build lies in a folder, `system/` or `development/`. It starts with a title, `Summary:` and `Read this when:`, each on its own line. Then: whose job, rules, example, good when, what is not here and where it comes instead, what is not known (`Q-NN`).
- At most 3 000 words. A feature names at most 6 000 altogether, so give what is read apart a heading of its own.
- A new invariant, and a new "Good when", gets its row in `docs/spec/development/test-cases.md`; `make spec-check` asks for it.
- A fact has one home; elsewhere, link to its heading. A heading names what a reader looks for and stays once merged, because features link to it.
- Numbers come from `tools/reference/`, between `<!-- BEGIN GENERATED: name -->` and `<!-- END GENERATED -->`, never typed.
- A rule that rests on a default decision cites it under the same heading: that is how it is found when the answer changes.
- Names come from `docs/discovery/glossary.md`; add a new one there. A numbered name such as `D-02` or `I-05` is never used again for something else.
- An ADR has `Status: Proposed`, `Accepted` or `Superseded by ADR-NNNN`, then context, decision, alternatives, consequences. An accepted one is superseded, not rewritten.

Before you hand it over, read it once only to remove, and once only for what is missing.
