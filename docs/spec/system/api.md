# Requests

Summary: what every request to the server shares, how errors look, and the few requests whose behaviour is fixed because figures, money or rights hang on them.
Read this when: you add or change a request, or build the page that sends one.

The exact list of requests, with every field, is made from the code by `make gen`. So this page has no copy of it. It holds only what has to be the same everywhere, and what a request must do however it is built. Paths and names below are proposals.

## What all requests share

Because the interface and every module rely on it (our choice):

- The path begins with the module that owns the record: `/api/v1/<module>/…`. [Architecture](architecture.md#the-path-of-a-request) follows one through the program.
- Decimal numbers are strings, `"2.88"`; days are `2026-10-22`, moments RFC 3339 in UTC. An unknown field in a request is refused.
- **What makes something carries an id chosen by the browser**, and names the organisation. Sent twice, it answers with what exists ([rules](../invariants.md#a-repeat)).
- **What changes something names the state the user saw.** If that is old, nothing changes and the answer holds the new one ([rules](../invariants.md#two-at-once)).
- A request that changes something for an organisation asks `accounts` first whether it is closed, unpaid, or the building archived or locked, unless [the table of what still works](../customers/subscription.md#what-stops-when-nobody-has-paid) allows it.
- A record of another organisation is answered exactly like one that doesn't exist (I-01).
- Work that takes longer than a page may wait is answered at once with a record that has a state, and done by an event.
- Answers of the program are never cached, prices for the public pages aside.
- Every answer names the version of the program, so that an open page can offer the new one. Requests of the version before keep working (S-11).

## Errors

A failure is a status and `{"error": {"kind", "code", "message", "data"}}`. The interface shows the Russian text of the `code`; `message` is English and for the log; `data` holds what the text needs, and nothing the reader may not see. Any other error is logged and answered as `internal`, with the number of the request.

| Kind | Status | Kind | Status |
| --- | --- | --- | --- |
| `sign_in` | 401 | `conflict`, `limit` | 409 |
| `forbidden` | 403 | `invalid` | 422 |
| `not_found` | 404 | `too_many` | 429 |
| `unavailable`: another part can't be reached | 503 | `internal` | 500 |

## The requests that count

| Request | Goes to | What it must do |
| --- | --- | --- |
| Upload a file | `ingestion` | name the organisation and the upload it belongs to; store the bytes and answer before reading them ([Reading the file](../journal/month.md#reading-the-file), [Many files](../journal/many-buildings.md#many-files-at-once)) |
| Type, correct or take back a day | `metering` | carry all six values and a reason; be refused if the day moved on meanwhile ([Which value counts](../numbers.md#which-value-counts)) |
| Say that the meter didn't work | `periods` | have `metering` store the days, then keep the cause ([The cause of lost hours](../journal/hard-months.md#the-cause-of-lost-hours)) |
| Move an end, split, change the closing day | `periods` | change both neighbours or neither ([The days a period has](../journal/period-days.md#the-days-a-period-has)) |
| Replace or reset a meter | `periods` | end the old chain and begin the new one as one step, or not at all ([rule](../journal/period-days.md#a-meter-that-is-replaced-or-reset)) |
| Close a period | `journals`, which calls `periods` | carry the fingerprint of the figures the keeper saw; close nothing if they differ; order the journal in the same step ([Closing](../journal/month.md#closing)) |
| Close a ticked list | `journals` | carry a fingerprint for each period; check the person's role before each ([Closing many](../journal/many-buildings.md#closing-many)) |
| Mark a journal, take a mark back | `journals` | add a mark, never change one ([The journal and its marks](../journal/month.md#the-journal-and-its-marks)) |
| Add a building or a metering point | `accounts`, `metering` | claim a unit before the record is stored (I-08) |
| Pay, add units, remove the card | `accounts` | charge once, only by the payer, never while another payment is unanswered (I-14, [Paying by card](../customers/paying.md#paying-by-card)) |
| The bank's message | `accounts` | count only with a valid signature and the sum we asked for; change nothing the second time ([rule](../customers/paying.md#paying-by-card)) |
| Where does this value come from? | `periods`, then `ingestion` | lead in two requests from a cell of the journal to the file, the line and the person, or to the rule (S-12, I-07) |
