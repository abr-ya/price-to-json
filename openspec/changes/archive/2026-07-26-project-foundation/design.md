## Context

This is the first implementation change for a greenfield Python CLI that extracts structured airport service prices from Russian PDF price lists. The repository already contains the MVP backlog and base requirements. The critical project principle is deterministic extraction first: AI is optional and must not be required for the baseline CLI or tests.

The foundation must support later changes without forcing them to redesign layout, packaging, test conventions, schemas, or dictionaries.

## Goals / Non-Goals

**Goals:**
- Create an installable Python 3.12 package using src-layout.
- Provide a lightweight CLI entry point that can be invoked after editable install.
- Configure pytest, Ruff, formatting, type checking, and pre-commit.
- Establish package modules that match planned extraction stages.
- Add baseline JSON schemas and seed dictionaries.
- Create fixture conventions for sample PDFs and manually annotated ground truth.
- Document local setup and sample document analysis workflow.

**Non-Goals:**
- Implement real OCR, preprocessing, table extraction, aircraft-price mapping, or validation logic.
- Choose the final primary OCR engine based on assumptions.
- Add a web interface, service API, or database.
- Require external AI credentials or network calls.

## Decisions

### 1. Package Layout

**Decision:** Use `src/airport_price_parser/` with subpackages for `domain`, `extractors`, `preprocessing`, `parsing`, `validation`, `normalization`, and `output`.

**Rationale:** A src-layout prevents accidental imports from the repository root and keeps future modules aligned with the backlog phases.

### 2. Tooling

**Decision:** Configure dependencies and development tools in `pyproject.toml`, with lightweight base/dev installation separated from OCR-heavy extras.

**Rationale:** One source of truth keeps setup simple. Use pytest for tests, Ruff for lint/format checks, and mypy for static typing. OCR packages may download large machine learning dependencies such as PyTorch, so contributors should be able to run the foundation CLI and tests without paying that cost.

### 2a. Optional OCR Installation

**Decision:** Keep `typer` and `pydantic` in base dependencies, put Docling, PaddleOCR, OCRmyPDF, and PyMuPDF in an `ocr` optional extra, and document when to install it.

**Rationale:** A working foundation and many deterministic parser tests do not need OCR engines. The OCR extra remains available for benchmark and extraction-quality work, where the large dependencies are justified.

### 2b. Install Preflight

**Decision:** Add a helper that previews dependency resolution before installing optional extras. It shows the resolved package list, best-effort wheel size estimates, the largest downloads, and requires an explicit install profile (`dev`, `ocr`, or `dev+ocr`) plus confirmation before running pip install.

**Rationale:** OCR dependency trees can include hundreds of megabytes of wheels. A preflight makes installation predictable on slow connections and lets contributors choose a lightweight path when OCR is not needed.

### 3. CLI Boundary

**Decision:** Add a minimal Typer CLI entry point that can report version/help and reserve future commands.

**Rationale:** The foundation should prove packaging works without pretending extraction exists yet.

### 4. Schemas and Dictionaries

**Decision:** Store JSON schemas under `schemas/` and seed dictionaries under `dictionaries/`.

**Rationale:** Schemas are external contracts, while dictionaries are project data used by parser and validation modules. Keeping them explicit makes later tests and user edits easier.

### 5. Fixtures and Ground Truth

**Decision:** Create fixture directories for PDFs, page selections, ground-truth annotations, and expected outputs. Include placeholder documentation but do not fabricate real PDF data.

**Rationale:** Later OCR benchmark work depends on real samples. The foundation should define the convention and let real documents be added deliberately.

## Risks / Trade-offs

**Risk: Heavy OCR dependencies may make installation slow or platform-sensitive.**  
Mitigation: Keep OCR packages in an optional `ocr` extra, keep imports lazy in future extractor modules, and ensure the baseline package imports without running OCR engines.

**Risk: Install size estimates may be incomplete.**  
Mitigation: Treat preflight sizes as best-effort. Use pip dry-run/report data for the resolved package list and package-index metadata or HTTP headers for size hints when available.

**Risk: Initial schemas may need changes once real extraction begins.**  
Mitigation: Include `schema_version` and keep schemas minimal enough for early iteration.

**Risk: Empty fixtures cannot validate real extraction quality.**  
Mitigation: This change only prepares the fixture layout; OCR benchmark is responsible for populating and measuring real samples.

## Migration Plan

N/A. This is the initial application scaffold.

## Open Questions

1. Which real PDF price lists will be used as the first fixtures?
2. Which OCR packages should remain in the `ocr` extra after the benchmark identifies primary and fallback engines?
3. Which type checker should remain long-term if mypy becomes too strict for OCR library wrappers?
