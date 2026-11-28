# UX decisions (benchmarks)

Purpose: borrow mechanisms, not looks. Audience: UX/design implementers. Status: drafted. Dependencies: none.
Inputs to read: none (documentation-based; live UIs not inspected — evidence is documentation-only).

| Source | Finding (mechanism) | URL | Decision | Affects |
|--------|---------------------|-----|----------|---------|
| YouTube Studio (upload/checks) | Persistent draft + resumable progress + checks stage before publish | https://support.google.com/youtube/answer/2853700 | Adopt: draft persists; checks (validation) gate publish (generate) | F2, F5 |
| Google Sheets/Docs | Autosave + version history + named versions | https://support.google.com/docs/answer/190843 | Adopt: autosave drafts; named template versions | F5, report revisions |
| Stripe Dashboard | Dense tables, status badges, event timeline, copyable IDs | https://stripe.com/docs/dashboard | Adopt: badges + timeline on period/report detail | Period/report pages |
| GitHub checks/Actions | Check list with annotations linking to failing line | https://docs.github.com/en/actions | Adopt: validation list links to exact row/cell | Validation review |
| Import wizards (Airtable/Notion/Power Query) | Upload → auto-detect → map → preview → fix error rows → confirm | https://support.airtable.com/docs | Adopt: 5-step wizard with fix-in-place | F2 import, F4 backfill |
| GOV.UK Design System | Error summary + "check your answers" + task list | https://design-system.service.gov.uk/ | Adopt: pre-generate review screen with error summary | F2 review |
| Carbone/JasperReports | Placeholders + repeating regions; overflow/pagination is the break point | https://carbone.io/docs | Adapt: binding kinds + explicit overflow (BLOCK default) | F5, 06/06b |
| Word Mail Merge / DocuSign / Figma inspector / Airtable mapping | Tag "where data goes" via field placement + inspector; verify via preview | https://support.microsoft.com/en-us/office | Adapt: grid selection + inspector + test-fill diff | F5 template builder |

All decisions feed 03 (flows) and 04 (components). No product look was copied.
