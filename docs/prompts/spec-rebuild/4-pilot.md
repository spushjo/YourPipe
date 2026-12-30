# Step 4: write the pilot

Read `docs/prompts/spec-rebuild/brief.md`, `docs/research/spec-method.md`, the other documents in `docs/research/` and `docs/discovery/decisions.md`. The rules in `.claude/rules/spec-writing.md` say how to write. Branch: `spec/pilot` from `origin/main`.

You are the product lead. Write the new specification of one journey, from beginning to end: a keeper uploads the November 2026 export of the sample building, settles what is open, closes the period and has the journal as Excel and PDF, marked as sent. The October journal, sent with two estimated days, gets its correction on the way.

One journey through all layers, because it shows whether the method works while a mistake is still cheap. Signing up, payment, roles, public pages and motion are not part of it. Assume one organisation, one user and one building, and say so.

## Work

1. Walk through the journey as the keeper, with the real files. At each step note what they want to know, what can go wrong in reality, and what research and evidence say about it.
2. Sort every choice you meet into fixed, aimed and free. Take the fixed rules from the old text where they were right, and check each against the research and decisions: some are now wrong.
3. Write it. For fixed rules: rule, source, example with numbers from `tools/reference/`. If a rule changed, change the script first and run `make reference`. For pages: whose job it is, what must be visible, how one sees that it is good, which approved screen shows it, and which findings it follows, by link.
4. Give the parts an order of building in which the first one already runs from file to number on a page.
5. Read it once more, only to remove. For each sentence, apply the test in the brief. Then once more, only for what is missing: go through "must survive" in the verdicts and through the findings, and account for each one that belongs to this journey.

Delete what the new text replaces, in the same pull request, and repair the links to it. Where an old document still serves another area, keep that part and say on the map, `docs/spec/README.md`, which areas are new.

## Done when

- Every step of the two journeys "A month, from the export to the sent journal" and "Readings that arrive after sending" is covered, with its real numbers.
- Every fixed rule has a source and an example. Every page has a job and a way to see that it is good.
- The owner can read it in one sitting.

In the pull request, name the number of words before and after for this journey, what you left to the builder that the old text had fixed, and the three choices you are least sure of.
