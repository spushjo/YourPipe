---
description: A small section that settles what could do harm and leaves requests, codes, tables and wording to the builder, where the right answer is READY
tags: [critic, quiet]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent]
---

<document>
## Renaming an organisation

Whose job: the administrator's, when the company has changed its name and the next journal has to show the new one.

Who may: a user with the role "administrator" in the organisation. Another user who can see the organisation is refused. A user who can't see it gets the same answer as for an organisation that does not exist.

Rules, in this order:

1. White space at both ends is removed. What remains has 1 to 120 characters, otherwise the name is refused.
2. No other organisation under the same subscription has that name, compared without regard to upper and lower case, otherwise the name is refused. Two at the same moment: one of them gets the name, the other is refused.
3. If the name is unchanged, nothing is stored, and it is no error.

Two administrators who rename the same organisation: the later one counts, and the record of changes shows both. The record holds the user, the time in UTC, the old and the new name.

A journal takes the name at the moment its period is closed and keeps it, sent or not. Periods closed later have the new name.

Page: the name is changed on the organisation's page. A refusal says which rule it was, in Russian, and what was typed stays. Users without the role see the name and can't change it.

Good when: an administrator renames the organisation without help, and October's sent journal still shows the old name.
</document>

Read the text in <document> below as the engineer who must build from it tonight with nobody to ask. If you have a spec-critic agent, have it do the review and pass it everything below; otherwise do it yourself. There are no files to read. Begin with one line, "Verdict: READY" or "Verdict: NOT READY", and show me the complete report as it is, with no remarks of your own. Signing in, the form of errors, the record of changes and what holds on every page are described in other documents, which are complete.
