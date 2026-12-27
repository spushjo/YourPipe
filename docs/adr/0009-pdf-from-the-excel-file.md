# ADR-0009: The PDF is made from the Excel file, by LibreOffice in a container of its own

Status: Proposed

Date: 2026-12-26

## Context

A journal is delivered as Excel and PDF (D-12, D-20). Both must show the same, and a further supplier's form must be a setting (D-03, principle 5 of the [product](../spec/product/overview.md#the-promise)). The architecture left open how the PDF is made.

## Decision

`journals` fills the template's workbook with excelize and sends it to **Gotenberg 9.8.0** (`gotenberg/gotenberg:9.8.0-libreoffice`), which returns the PDF. Gotenberg runs as the service `pdf` in `deploy/compose.yaml`, reachable from the program only, without a way to the internet, with 1 GB of memory. Its address is the setting `PDF_URL`; a program that runs `journals` does not start without it.

- The conversion is background work after closing, never part of a request, with one exception: a platform administrator who tries a template waits for it. If the service doesn't answer, that is an outage (`unavailable`): the journal waits and is made as soon as it is back.
- The font is Arial in the workbook and Liberation Sans in the PDF, which has the same widths and comes with the image.
- Both files are stored together at the end, so nobody can download one without the other. Nothing is ever converted twice, so a newer LibreOffice changes no old journal.

## Tried

On 26 December 2026 with the sample's sheet `10.26 2`, filled by excelize 2.11.1: one A4 page with every line and the note box of point 61, in 0.64 s, with 118 MB of memory in use. Two things went wrong and are now rules in [The workbook of a template](../spec/modules/journals/templates.md#the-workbook-of-a-template): dates with Excel's own short format came out as `10/5/2026`, and sheets that were deleted left their texts in the file.

## Alternatives

- **Drawing the PDF in Go.** No container, but every form would need its layout written a second time, in code, and the two files could differ.
- **Drawing it from the workbook's cells with a library of our own.** It would have to repeat borders, merged cells, wrapping, number formats and text boxes, for forms we haven't seen.
- **Printing a web page with Chromium.** Again a second layout for each form.

## Consequences

- One more container, 375 MB to download. `deploy/compose.dev.yaml` and `make db` start it too, and the tests use the real one. It has no data of its own and needs no backup.
- LibreOffice reads a file that only we made, never one that a user uploaded.
- 300 journals closed on one evening take some 5 minutes with one worker.
