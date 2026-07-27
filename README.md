# Airport Price Parser

Airport Price Parser is a Python CLI project for extracting structured airport service prices from PDF price lists. The MVP prioritizes deterministic OCR and table parsing, with optional AI review deferred until the core extraction pipeline is reliable.

The key output relationship is:

```text
service + aircraft or aircraft group + price + billing unit
```

## Current Status

This repository is in the `project-foundation` OpenSpec change. The current scaffold provides package metadata, a minimal CLI, schemas, dictionaries, fixture layout, and smoke tests. Real OCR extraction is intentionally not implemented yet.

## Setup

Use the repository-local virtual environment for all Python work:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install -U pip
.venv/bin/python -m pip install -e ".[dev]"
```

OCR packages are intentionally optional because they can download large machine learning dependencies such as PyTorch. Install them only when working on OCR benchmark or extraction quality:

```bash
.venv/bin/python -m pip install -e ".[ocr]"
```

For a full development environment with OCR support:

```bash
.venv/bin/python -m pip install -e ".[dev,ocr]"
```

### Lightweight vs Full Install

Use `.[dev]` for normal foundation work, CLI development, schemas, dictionaries, tests, linting, and type checking. This keeps setup fast and avoids downloading OCR/model runtimes.

Use `.[ocr]` or `.[dev,ocr]` when working on PDF recognition quality, OCR benchmarks, Docling/PaddleOCR wrappers, or table extraction from real documents. These dependencies may pull large Python wheels. For example, PyTorch wheels can be roughly 500 MB or more, and OCR stacks may add additional model/runtime packages. Keeping OCR optional makes the MVP usable even on slow connections or short setup windows.

Before running a full OCR install, use the install preflight. It resolves the package list, estimates download sizes when package indexes expose wheel sizes, shows the largest packages first, and supports explicit install profiles:

```bash
.venv/bin/python scripts/install_preflight.py dev
.venv/bin/python scripts/install_preflight.py ocr
.venv/bin/python scripts/install_preflight.py dev+ocr
```

Size estimates are best-effort: pip can produce a resolved install report before installation, but exact wheel sizes depend on the package index and selected platform wheel.

To install after preview, add `--install`. The helper will ask for `yes` before running pip:

```bash
.venv/bin/python scripts/install_preflight.py dev --install
```

## Development Commands

```bash
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format .
.venv/bin/python -m mypy
.venv/bin/airport-price-parser --help
```

OpenSpec workflow:

```bash
openspec list
openspec status --change project-foundation
openspec archive --change project-foundation
```

## Project Layout

- `src/airport_price_parser/` - Python package and CLI entry point.
- `schemas/` - JSON Schema contracts for raw and normalized output.
- `dictionaries/` - seed domain dictionaries for aircraft, billing units, and currencies.
- `tests/` - smoke tests and future parser tests.
- `tests/fixtures/` - source PDFs, selected pages, ground truth, and expected output files.
- `openspec/` - planning artifacts and change lifecycle.

## Limitations

The CLI currently exposes version/help only. OCR benchmark, preprocessing, table extraction, aircraft-price mapping, validation, and normalized output generation are planned as later OpenSpec changes.
