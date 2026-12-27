# journals: tables

Summary: every table of `journals` with its fields.
Read this when: you write a migration or a query in `journals`.

How to read the table is in [Data](../../system/data.md#how-to-read-the-tables), unique keys and indexes are in [Storage](../../system/storage.md).

## Tables

| Entity | Kind | Fields |
| --- | --- | --- |
| `supplier` | organisation | `name text`; `resource`; `journal_template_id`; `archived_at?` |
| `supplier_requisite` | organisation, fixed | what a form asks for and no meter knows: `building_id`; `metering_point_id?`, null if it holds for the whole building; `field text`, a name from the template; `value text`. The newest row counts |
| `building_supplier` | organisation | `building_id`, unique; `supplier_id?`; `due_day smallint?`, 1 to 31: the day the supplier wants the journal |
| `journal_template` | open: the same for everybody | `name text`; `standard boolean`; `version integer`; `state` (`draft`, `published`, `replaced`, `withdrawn`); `definition jsonb` ([fields](templates.md#what-a-journal-template-describes)); `workbook bytea`; `tried bytea?`, as for a profile; `published_at?` |
| `template_trial` | open: made from made-up periods | `journal_template_id`; `number smallint`; `xlsx bytea`; `pdf bytea`; `made_at`; unique by template and number |
| `journal` | organisation, fixed | `period_id`; `statement_id`; `correction_number integer`, 0 for the first; `journal_template_id`; `serial_number text`, `model text`; `requisites jsonb`, as they were; `building_address text`; `organisation_name text`; `month date`, `first_day`, `last_day`, for lists |
| `journal_mark` | organisation, fixed | `journal_id`; `state` (`ready`, `failed`, `sent`, `accepted`, `returned`, `replaced`); `on_day date?`; `reason text?` |
| `journal_file` | organisation, fixed | `journal_id`; `format` (`pdf`, `xlsx`); `sha256`; `bytes`; unique by journal and format |
| `old_journal` | organisation | a journal from before the platform: `building_id`; `name text`; `note text?`; `size`; `sha256`; `bytes`; `removed_at?`, which hides it |
| `journals_measure` | open: counts, no content | as `periods_measure` |
| `journals_change` | organisation, fixed | see [Record of changes](../accounts/record-of-changes.md#fields) |

The state of a journal is its newest mark, so that the journal itself can be a table that nothing changes.
