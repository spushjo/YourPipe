---
paths:
  - "docs/spec/**"
  - "docs/adr/**"
---

# Writing spec documents and ADRs

The reader is a session that builds from this text at night with nobody to ask. Every sentence should settle something it would otherwise guess.

- A spec document starts with a title, then `Summary:` (what it settles) and `Read this when:` (the situations that need it), each on its own line. An ADR has a line `Status: Proposed`, `Accepted` or `Superseded by ADR-NNNN`, then context, decision, alternatives and consequences.
- Each fact has one home. Elsewhere, link to its heading. `.claude/skills/spec/documents.md` says which document is home to what.
- A document lies in the folder of its topic and stands on the map, `docs/spec/README.md`, in the same pull request. Every module has the same two files beside its rules: `data.md` for tables and what is stored in them, `api.md` for requests, errors with their texts, and operations for other modules. What only one module needs goes into its folder, what holds for all into `system/`.
- `make spec-check` finds the shared lists by their headings (`LISTS` in `tools/kit/spec_lists.py`), such as "Tables", "Requests" and "What an error says". Keep these words.
- Names. A document is called after what it settles, in the most ordinary word and without a number. Write it with its ending: `closing.md` is the document, `periods` the module. A heading names the thing a reader looks for ("A day without readings", not "Edge cases" or "3.2 Details"), and stays as it is once merged, because features link to it. A field, state or error code is the glossary's word in lower case with underscores. Numbered names are only `D-` decisions, `Q-` questions, `E-` findings, `S-` scenarios, `C-` capabilities, `I-` invariants, `F-` features and `ADR-`; a number is never used again for something else.
- State where a rule comes from: `D-NN`, a finding in `docs/discovery/evidence.md`, a numbered point of the methodology, or the contract with the supplier. A rule you had to choose yourself says so and says why. A rule that rests on a default decision cites it under the same heading, because that is how it is found when the answer changes.
- Give every rule about numbers a worked example from the real files. Numbers come from a script in `tools/reference/`, between `<!-- BEGIN GENERATED: name -->` and `<!-- END GENERATED -->`, never typed.
- Describe what happens at the edges: missing, late, repeated, contradicting and zero input. "Handled gracefully" and "as appropriate" settle nothing.
- Use the names in `docs/discovery/glossary.md`. Add a new one there in the same pull request, or propose it in the Handover if your branch may not change the glossary, and take the most ordinary word: user, organisation, file. A new thing that others belong to first has to show what it knows that no existing one does.
- Interface text appears once, in Russian, exactly as the user will read it: an error in the `api.md` of its module, a message in `accounts/messages.md`, the printed form in `journals/form.md`, everything else in `interface/`.
- Leave out what the code will show better: class diagrams, file lists that restate the tree, code longer than a signature.
- A document has one topic and at most 3 000 words; the check refuses more. A long one is read badly and costs every session that opens it. Split it by topic, not by length.
- To change an accepted ADR, write a new one that supersedes it.
