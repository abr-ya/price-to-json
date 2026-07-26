## Why

The repository currently contains product requirements, OpenSpec workflow files, and an MVP backlog, but it does not yet have an installable application skeleton. The first implementation slice needs to establish the Python package, development tooling, baseline schemas, dictionaries, and fixture layout required by later OCR, parsing, mapping, and validation changes.

This foundation should make the project runnable and testable before adding extraction engines. It also creates the ground-truth workspace needed to measure future OCR and aircraft-price mapping accuracy.

## What Changes

- Add a Python 3.12 src-layout package for the airport price parser CLI.
- Configure packaging, lightweight runtime dependencies, optional OCR dependencies, development dependencies, linting, formatting, type checking, and tests.
- Create the initial module structure for domain models, extractors, preprocessing, parsing, validation, normalization, and JSON output.
- Seed domain data dictionaries for aircraft, billing units, and currencies.
- Add JSON schemas for raw extraction output and normalized airport price list output.
- Create fixture directories for PDFs, selected pages, ground-truth annotations, and expected outputs.
- Add starter documentation for setup, development workflow, and sample document analysis.

## Capabilities

### New Capabilities

- `project-setup`: Initializes the Python project structure, dependencies, development tooling, package entry point, schemas, dictionaries, fixture layout, and setup documentation.

### Modified Capabilities

<!-- No existing capabilities are being modified -->

## Impact

- New directories: `src/airport_price_parser/`, `tests/`, `tests/fixtures/`, `dictionaries/`, `schemas/`, and `examples/`.
- New package metadata and tool configuration in `pyproject.toml`, including an `ocr` optional extra for large OCR/ML dependencies.
- New CLI entry point placeholder, expected as `airport-price-parser`.
- New baseline schema files for raw extraction and normalized JSON.
- New fixture and ground-truth conventions for future benchmark and regression changes.
- No OCR extraction behavior is implemented in this change beyond dependency/tooling readiness.
