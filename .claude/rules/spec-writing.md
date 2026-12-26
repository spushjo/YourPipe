---
paths:
  - "docs/spec/**"
  - "docs/adr/**"
---

# Writing spec documents and ADRs

The reader is a session that builds from this text at night with nobody to ask. Every sentence should settle something it would otherwise guess.

- A spec document starts with a title, then `Summary:` (what it settles) and `Read this when:` (the situations that need it), each on its own line. An ADR has a line `Status: Proposed`, `Accepted` or `Superseded by ADR-NNNN`, then context, decision, alternatives and consequences.
- Each fact has one home. Elsewhere, link to its heading. `.claude/skills/spec/documents.md` says which document is home to what.
- Names. A document is called after the module or topic it settles, in the most ordinary word and without a number. Write it with its ending: `periods.md` is the document, `periods` the module. A heading names the thing a reader looks for ("A day without readings", not "Edge cases" or "3.2 Details"), and stays as it is once merged, because features link to it. A field, state or error code is the glossary's word in lower case with underscores. Numbered names are only `D-` decisions, `Q-` questions, `E-` findings, `S-` scenarios, `C-` capabilities, `I-` invariants, `F-` features and `ADR-`; a number is never used again for something else.
- State where a rule comes from: `D-NN`, a finding in `docs/discovery/evidence.md`, a numbered point of the methodology, or the contract with the supplier. A rule you had to choose yourself says so and says why. A rule that rests on a default decision cites it under the same heading, because that is how it is found when the answer changes.
- Give every rule about numbers a worked example from the real files. Numbers come from a script in `tools/reference/`, between `<!-- BEGIN GENERATED: name -->` and `<!-- END GENERATED -->`, never typed.
- Describe what happens at the edges: missing, late, repeated, contradicting and zero input. "Handled gracefully" and "as appropriate" settle nothing.
- Use the names in `docs/discovery/glossary.md`. Add a new one there in the same pull request, and take the most ordinary word: user, organisation, file. A new thing that others belong to first has to show what it knows that no existing one does.
- Interface text appears once, in `screens.md` or, for the printed form, `journals.md`, in Russian, exactly as the user will read it.
- Leave out what the code will show better: class diagrams, file lists that restate the tree, code longer than a signature.
- Past about 400 lines a document is read badly and costs every session that opens it. Split it by topic.
- To change an accepted ADR, write a new one that supersedes it.
