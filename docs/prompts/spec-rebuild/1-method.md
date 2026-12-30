# Step 1: how our specification is written

Read `docs/prompts/spec-rebuild/brief.md` first. Branch: `kit/spec-method` from `origin/main`.

You are the technical lead who decides how this team writes specifications. Find out what makes a spec work when AI sessions build from it, turn that into rules short enough to be followed, and judge the present text by them. You don't rewrite the spec in this session.

## Research

Answer these questions from sources. Prefer whoever ran the thing and reports what happened over whoever recommends it.

1. How much should a spec settle, and what is better left to the builder? What happened when teams settled too much, or too little?
2. In which form is a requirement both understood and testable?
3. How is a spec cut so that a session reads only what its task needs?
4. How does a team notice that a spec is wrong or incomplete before the app is finished?

Places to start, all reachable on 30 December 2026. Go beyond them.

- Anthropic: [Harness design for long-running apps](https://www.anthropic.com/engineering/harness-design-long-running-apps) (the planner's spec was kept high-level on purpose), [Effective context engineering](https://www.anthropic.com/engineering/effective-context-engineering-for-ai-agents), [Claude Code best practices](https://code.claude.com/docs/en/best-practices)
- [Design docs at Google](https://www.industrialempathy.com/posts/design-docs-at-google/), on trade-offs, non-goals and length
- GitHub's [Spec Kit template](https://github.com/github/spec-kit/blob/main/templates/spec-template.md), on stories with priorities, each testable alone
- [EARS](https://alistairmavin.com/ears/), sentence patterns for requirements
- [How to write a good spec for AI agents](https://addyosmani.com/blog/good-spec/), an overview that is mostly opinion

## Start from this idea and try to break it

An **area** is something a user gets done, or a set of rules several areas share. Its document has the goal and who has it, the fixed rules with source and example, how one sees that it is good, what it leaves out, and links to the research. Areas have an order of building. A session that builds one feature reads about 6,000 words of spec at most; that figure is a guess of mine, so correct it if you find better.

<example>
The present text, `docs/spec/interface/month.md`, on closing several periods, shortened:

"A tick belongs to a row one can see: another month, group, search or supplier removes all ticks. … The browser sends the requests one after another. Closing can't be undone, so a slip must not decide which periods are closed: until the last answer, Esc and a click outside do nothing, the dialog's button for closing it is inactive, and the browser asks before the page is left. Whoever leaves all the same stops it after the request on its way; what wasn't reached stays open."

The same, sorted into fixed, aimed and free:

**Close several periods at once.** For a keeper with 50 buildings on the last evening (C-13, C-17). Build after closing one period works.

Rules:
- Before anything is closed, the keeper sees heat, estimated days and typed days of each chosen building.
- Only periods the keeper can see at that moment can be among the chosen.
- Each period is closed with exactly the figures that were shown. If they changed meanwhile, it stays open and says why.
- One that fails doesn't stop the others.

Good when: of 40 chosen periods, one gets a new file while the dialog is open. 39 close, the one is listed with its reason, and a keeper who left the page halfway can tell on return which are closed.

The behaviour of keys, buttons and requests on the way there is the builder's.
</example>

## Judge the present text

Go through every document in `docs/spec/`. For each: what is **fixed** and must survive, what is **aimed** and needs a goal and research, what is **free** and goes, and what is missing. A line or two each is enough; name the headings that must survive, because later sessions rely on that list.

## Write

1. `docs/research/spec-method.md`: the answers with their sources, what you took and what you left out, where the evidence is thin, and the verdict on each document.
2. `.claude/rules/spec-writing.md`, new. It loads whenever somebody edits the spec, and its present wording caused much of the bloat. Give reasons with the rules, and one example in place of several rules.
3. `.claude/skills/spec/SKILL.md` and `documents.md`: replace the checklist by the new areas, in the order in which they are built. A finding from a reader leads to new text only if a wrong guess there does harm. The first area is the journey "A month, from the export to the sent journal".
4. A list, in the research document, of what in `tools/kit/check.py`, `spec_lists.py` and their tests expects the old structure, and at which step of the rebuild each has to change. Branches named `spec/` can't change `tools/kit/`, and each merge on the way has to pass `make verify`, so make now whatever change the pilot will need. If the backlog stays closed until the rebuild is finished, that is right.

Add `docs/research/` to the table of folders in `README.md`.

## Done when

The owner can decide by reading one before-and-after example from our own spec, better than mine above. The new rules are shorter than the ones they replace. Every present document has a verdict. Whatever you could not support with a source is marked as our own judgement.
