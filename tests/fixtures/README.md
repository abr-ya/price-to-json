# Test Fixtures

Use this directory for representative airport price list samples and manually annotated ground truth.

Do not commit confidential customer data, credentials, unrelated personal data, or documents whose license does not allow repository storage. Prefer short samples that preserve table structure while minimizing sensitive context.

Suggested layout:

- `pdfs/` - original source PDFs used for benchmark and regression tests.
- `pages/` - selected page images or extracted page subsets.
- `ground-truth/` - manually annotated JSON for services, aircraft, prices, billing units, and mappings.
- `expected/` - expected raw and normalized outputs from deterministic parser runs.

