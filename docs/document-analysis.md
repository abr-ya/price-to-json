# Document Analysis

Use this file to record observations from representative airport price list PDFs before implementing extraction logic.

## Sample Inventory

| Sample ID | Source File | Pages Reviewed | Document Type | Notes |
| --- | --- | ---: | --- | --- |
| TBD | `tests/fixtures/pdfs/` | TBD | electronic / scanned / mixed | Add after samples are selected |

## Table Patterns

Record table orientation and structure:

- Aircraft in columns, services in rows.
- Aircraft in rows, services in columns.
- Grouped aircraft labels, such as `An-24, An-26`.
- Weight categories, such as aircraft up to a listed tonnage.
- Merged headers or multi-page continuations.

## Ground Truth Notes

For each selected page, capture:

- service names as printed;
- aircraft labels as printed;
- exact price cells;
- billing units and currencies;
- source coordinates when available;
- any ambiguity that should produce `review_recommended` or `review_required`.

## Extraction Risks

Track OCR and parsing risks here as samples are added:

- Cyrillic/Latin lookalikes in aircraft names.
- Numeric OCR errors such as `O/0`, `I/1`, `З/3`, `S/5`.
- Shifted table columns or lost merged cells.
- Missing billing units inherited from headers.

