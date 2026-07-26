## 1. Package and Tooling

- [ ] 1.1 Create Python package structure with `pyproject.toml`, `src/airport_price_parser/`, and `tests/`.
- [ ] 1.2 Configure Python 3.12 package metadata, editable install support, and `airport-price-parser` CLI entry point.
- [ ] 1.3 Add runtime dependencies for Typer, Pydantic, Docling, PaddleOCR, OCRmyPDF, and PyMuPDF.
- [ ] 1.4 Add development dependencies for pytest, Ruff, mypy, and pre-commit.
- [ ] 1.5 Configure pytest, Ruff formatting/linting, and mypy in `pyproject.toml`.
- [ ] 1.6 Add or update `.gitignore` for Python caches, build artifacts, virtualenvs, coverage, local data, and secrets.

## 2. Source Layout

- [ ] 2.1 Create `src/airport_price_parser/__init__.py` with package version metadata.
- [ ] 2.2 Create a minimal Typer CLI module that supports help/version output.
- [ ] 2.3 Create planned subpackages: `domain/`, `extractors/`, `preprocessing/`, `parsing/`, `validation/`, `normalization/`, and `output/`.
- [ ] 2.4 Add placeholder module docstrings or package initializers where useful, without implementing OCR behavior.

## 3. Schemas and Dictionaries

- [ ] 3.1 Create `schemas/raw-extraction.schema.json` for document/page/table/cell-level raw output.
- [ ] 3.2 Create `schemas/airport-price-list.schema.json` for normalized price list items with source and quality metadata.
- [ ] 3.3 Create `dictionaries/aircraft.json` with an initial set of common aircraft models and spelling variants.
- [ ] 3.4 Create `dictionaries/billing_units.json` with minimal billing unit mappings.
- [ ] 3.5 Create `dictionaries/currencies.json` with minimal currency mappings.

## 4. Fixtures and Documentation

- [ ] 4.1 Create fixture directories for source PDFs, selected pages, ground-truth JSON, and expected outputs.
- [ ] 4.2 Add fixture README guidance explaining that real PDFs must not include secrets or unrelated customer data.
- [ ] 4.3 Create `docs/document-analysis.md` template for recording sample table structures and extraction risks.
- [ ] 4.4 Create or update `README.md` with setup, development commands, project goals, and current limitations.

## 5. Validation

- [ ] 5.1 Add a smoke test that imports the package.
- [ ] 5.2 Add a CLI smoke test for help or version output.
- [ ] 5.3 Run `pytest` successfully.
- [ ] 5.4 Run Ruff checks successfully.
- [ ] 5.5 Run type checking successfully or document any dependency-related limitation.
