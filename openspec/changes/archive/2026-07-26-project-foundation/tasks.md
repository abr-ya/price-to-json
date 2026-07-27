## 1. Package and Tooling

- [x] 1.1 Create Python package structure with `pyproject.toml`, `src/airport_price_parser/`, and `tests/`.
- [x] 1.2 Configure Python 3.12 package metadata, editable install support, and `airport-price-parser` CLI entry point.
- [x] 1.3 Add lightweight runtime dependencies for Typer and Pydantic, and move Docling, PaddleOCR, OCRmyPDF, and PyMuPDF into an optional `ocr` extra.
- [x] 1.4 Add development dependencies for pytest, Ruff, mypy, and pre-commit.
- [x] 1.5 Configure pytest, Ruff formatting/linting, and mypy in `pyproject.toml`.
- [x] 1.6 Add or update `.gitignore` for Python caches, build artifacts, virtualenvs, coverage, local data, and secrets.
- [x] 1.7 Add an install preflight helper that previews resolved packages, estimates large wheel downloads, and prompts for `dev`, `ocr`, `dev+ocr`, or cancel before installation.

## 2. Source Layout

- [x] 2.1 Create `src/airport_price_parser/__init__.py` with package version metadata.
- [x] 2.2 Create a minimal Typer CLI module that supports help/version output.
- [x] 2.3 Create planned subpackages: `domain/`, `extractors/`, `preprocessing/`, `parsing/`, `validation/`, `normalization/`, and `output/`.
- [x] 2.4 Add placeholder module docstrings or package initializers where useful, without implementing OCR behavior.

## 3. Schemas and Dictionaries

- [x] 3.1 Create `schemas/raw-extraction.schema.json` for document/page/table/cell-level raw output.
- [x] 3.2 Create `schemas/airport-price-list.schema.json` for normalized price list items with source and quality metadata.
- [x] 3.3 Create `dictionaries/aircraft.json` with an initial set of common aircraft models and spelling variants.
- [x] 3.4 Create `dictionaries/billing_units.json` with minimal billing unit mappings.
- [x] 3.5 Create `dictionaries/currencies.json` with minimal currency mappings.

## 4. Fixtures and Documentation

- [x] 4.1 Create fixture directories for source PDFs, selected pages, ground-truth JSON, and expected outputs.
- [x] 4.2 Add fixture README guidance explaining that real PDFs must not include secrets or unrelated customer data.
- [x] 4.3 Create `docs/document-analysis.md` template for recording sample table structures and extraction risks.
- [x] 4.4 Create or update `README.md` with setup, development commands, project goals, and current limitations.

## 5. Validation

- [x] 5.1 Add a smoke test that imports the package.
- [x] 5.2 Add a CLI smoke test for help or version output.
- [x] 5.3 Run `pytest` successfully.
- [x] 5.4 Run Ruff checks successfully.
- [x] 5.5 Run type checking successfully or document any dependency-related limitation.
