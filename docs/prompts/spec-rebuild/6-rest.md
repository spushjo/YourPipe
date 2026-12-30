# Step 6: one more area

Read `docs/prompts/spec-rebuild/brief.md`, `docs/research/spec-method.md`, the judgement at the head of `docs/research/trial-notes.md`, and the research that concerns the area. The area is in the message that sent you here; if it is missing, take the next one from `.claude/skills/spec/documents.md` that is not marked as new on the map. Branch: `spec/<area>` from `origin/main`.

Write this area the way the pilot is written after the trial. The pilot is your model for form and depth; where the two rulebooks and the pilot disagree, say so in the pull request.

1. Start from the user's job and its place in the order of building, not from the old documents.
2. Take over what the verdicts say must survive. Check each rule against research and decisions.
3. If something important has no research behind it, look it up now and add the finding to the theme's document. If it needs the owner, name the blocker and write what does not depend on it.
4. Look for contradictions with the areas that are already new. Correct the one that is wrong.
5. Read once to remove and once for what is missing, as in the pilot.
6. Delete what is replaced, repair the links and mark the area as new on the map.

The public pages and motion are approved and drawn. For them, keep what the pictures can't show, link to the design for the rest, and expect to remove most of the text.

## When no old area is left

Do this in a session of its own, on `kit/spec-rebuilt`: change `tools/kit/check.py`, `spec_lists.py` and their tests to the new structure, as `docs/research/spec-method.md` lists. Bring `.claude/CLAUDE.md`, the skills and `README.md` in line with it. Follow each journey through the new text once, from click to stored row and back, and name every step without a home. Then delete `docs/prompts/spec-rebuild/` and tell the owner that `/backlog` is next.
