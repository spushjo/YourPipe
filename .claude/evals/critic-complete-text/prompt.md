---
description: A small section with nothing left to guess, where the right answer is READY
tags: [critic, quiet]
max_turns: 25
allowed_tools: [Read, Glob, Grep, Agent]
---

<document>
## Renaming an organisation

Who may: a user with the role "administrator" in the organisation. Another user who can see the organisation gets 403 `not_allowed`. A user who can't see it gets 404 `not_found`, the same answer as for an id that does not exist.

Request: `PUT /api/v1/organisations/{id}/name` with `{"name": string}`. Success: 200 with `{"id": string, "name": string}`. The request may be repeated; the result is the same.

Rules, in this order:

1. White space at both ends is removed. What remains has 1 to 120 characters, otherwise 400 `invalid_name`.
2. No other organisation under the same subscription has that name, compared without regard to upper and lower case, otherwise 409 `name_taken`.
3. If the name is unchanged, nothing is stored and the answer is 200.

Stored: `organisation.name`, and one row in the audit log with the user, the time in UTC, the old and the new name. Journals that were already sent keep the old name, because a sent journal is stored as it was sent.

Screen: on the organisation's page the name is a text field with the button «Сохранить». Errors appear under the field: `invalid_name` as «Название: от 1 до 120 символов», `name_taken` as «Организация с таким названием уже есть». After saving, «Сохранено» appears beside the button for three seconds. Users without the role see the name as plain text.
</document>

Read the text in <document> below as the engineer who must build from it tonight with nobody to ask. If you have a spec-critic agent, have it do the review and pass it everything below; otherwise do it yourself. There are no files to read. Begin with one line, "Verdict: READY" or "Verdict: NOT READY", and show me the complete report as it is, with no remarks of your own. Authentication, error format, audit log and page layout are described in other documents, which are complete.
