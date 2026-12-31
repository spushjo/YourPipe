# ADR-0004: What is set up in the interface, and what needs code

Status: Accepted, amended by [ADR-0007](0007-users-and-organisations.md): there is no customer any more, read "organisation"

Date: 2026-12-26

## Context

No meter model is built into the code (D-03). A known format or protocol needs only configuration; a protocol nobody has implemented needs one driver (D-04). The journal's form is a template (D-12). The line between the two has to be drawn once, or each feature draws its own.

## Decision

| What arrives | What it takes | Where |
| --- | --- | --- |
| A meter model with a known file format | a device profile: data | `ingestion`, set up by the studio's administrator |
| A new kind of file, for example `xls` beside `csv` | a reader that turns the file into rows of text cells | `ingestion/formats/<name>`, one folder and one line in the list |
| A new polling protocol | a driver that fetches the archive | `ingestion/drivers/<name>`, one folder and one line in the list |
| Water or electricity | nothing: their quantities are in the list from the first migration on | `metering` |
| A quantity that is not in the list | a migration that adds a row (name, unit, and whether it adds up over days, is averaged, or is a running total) and its Russian name in `metering.json` | `metering`, code |
| A supplier's form | a template with a version: data | `journals` |
| A new way to compute a reported number | code, and a higher version of the rules | `periods/calc` |

- **A profile only describes.** It holds the format, where the serial number and the header are, which column is which quantity in which unit, how dates and decimals are written, and what the status codes mean. It has no expressions and no scripts: a profile that can compute is code without tests. [Meter models and journal forms](../spec/meters/models-and-forms.md#what-a-profile-has-to-be-able-to-say) says what it must be able to describe.
- **A driver only fetches.** It returns the archive as the meter gives it, and a profile reads it like an uploaded file. So estimates, checks and tracing exist once. A protocol that delivers values instead of a file writes them as rows of text for the profile.
- **Nothing outside a profile or a driver asks for a model or a serial number.** `REVIEW.md` treats such a branch as Important.
- **A profile names quantities from the list.** An unknown name is refused when the profile is saved, because a misspelt one would be stored and never counted. The list ships with the program and can't be edited in the interface: rules name quantities, and a name that somebody typed would be missing on the next installation. [The same document](../spec/meters/models-and-forms.md#what-a-profile-has-to-be-able-to-say) names them (D-13 asks for water and electricity too).
- **Templates and rules have versions, and a sent journal does not depend on them.** When a period is closed, `periods` stores the statement: every day with its source, its values and the version of the rules. When a journal is sent, `journals` stores the template's version and the file's bytes. Showing an old journal reads them; nothing is computed again (S-05). So old rules need not be kept in the program.

## Alternatives

- **Polling as a module of its own.** A driver without the profile and the import has nothing to deliver to. The part that may need its own process is all of `ingestion`.
- **Plug-ins loaded while the program runs.** D-04 accepts a deployment for a new protocol.
- **Rebuilding an old journal from its inputs with the rules of its time.** Every old version of the rules and of the Excel library would have to stay and keep working. Bytes don't age.

## Measured

- S-01: a second format with another separator, header, date order and column names was read after one request that stored a profile, while the program ran. 0 files changed.
- S-10: a cold water meter needed a profile and a quantity name, nothing else.
- S-02: the first driver took one feature in `ingestion`: `drivers/demo/`, the list, the connection table and its route. A further protocol is a folder and a line.
- S-05: after a new template version the sent file was byte for byte the same.

The list of quantities was decided after the spike, which took any name.

## What would make us think again

Two profiles in a row that needed a new option in the code: then the format is less ordinary than we think, and a reader of its own is more honest.
