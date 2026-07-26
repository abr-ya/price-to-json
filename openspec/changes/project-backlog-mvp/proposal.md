## Why

This project needs a complete implementation backlog from initial setup through MVP delivery. The backlog will structure the development of an airport price list parser that extracts structured pricing data (services, aircraft, prices, billing units) from PDF documents. A comprehensive backlog ensures systematic development, proper testing at each stage, and clear milestones from research through production-ready CLI tool.

## What Changes

- Create complete project structure (Python package, dependencies, configuration)
- Implement multi-engine OCR benchmark system to compare Docling, PaddleOCR, and OCRmyPDF
- Build deterministic extraction pipeline with primary and fallback engines
- Develop critical aircraft-price mapping module to preserve table relationships
- Implement two-level JSON output (raw extraction + normalized results)
- Create rule-based quality control system with three-tier status (accepted/review_recommended/review_required)
- Build comprehensive validation for prices, aircraft names, and table structure
- Develop optional AI integration for review and normalization modes
- Create CLI with extract, compare, and validate commands
- Implement regression test suite with ground truth data

## Capabilities

### New Capabilities

- `project-setup`: Project initialization including Python package structure, dependencies (Docling, PaddleOCR, OCRmyPDF, Typer, Pydantic, pytest), configuration files, and development environment
- `ocr-benchmark`: OCR engine comparison framework that evaluates Docling, PaddleOCR, and native PDF extraction against ground truth data, measures accuracy on table structure, and selects primary/fallback extractors
- `pdf-preprocessing`: PDF page analysis, rotation/alignment correction, scan quality detection, and image rendering pipeline using OCRmyPDF and PyMuPDF
- `table-extraction`: Core extraction engine that recognizes document structure, identifies tables, extracts rows/columns/merged cells, and produces raw JSON output
- `aircraft-price-mapper`: Critical module that determines table orientation (aircraft in rows vs columns), handles grouped aircraft entries, maps prices to correct aircraft models, and preserves exact table relationships
- `price-validation`: Rule-based price checking including numeric validation, OCR error detection (O/0, I/1, З/3), decimal separator handling, and correction tracking with quality flags
- `aircraft-dictionary`: Local aircraft name dictionary with spelling variants (Cyrillic/Latin, with/without spaces/hyphens), normalization rules, and weight category handling
- `quality-scoring`: Three-tier quality status system (accepted/review_recommended/review_required) with confidence scores, review reason tracking, and validation rule results
- `json-output`: Two-level JSON generation (raw extraction result + normalized price list) with schema validation, source tracking (page/table/row/column), and warning collection
- `ai-integration`: Optional AI modes (off/review/normalize) for disputed item review, name normalization, and quality suggestions without changing core extraction results
- `cli-interface`: Typer-based CLI with extract, compare, and validate commands, page selection, extractor choice, AI mode selection, and output formatting
- `regression-testing`: Comprehensive test suite with PDF fixtures, ground truth data, regression checks for price/aircraft accuracy, and CI/CD integration

### Modified Capabilities

<!-- No existing capabilities are being modified -->

## Impact

- New Python project structure in repository root
- New dependencies: Docling, PaddleOCR, OCRmyPDF, PyMuPDF, Typer, Pydantic, pytest
- New directories: `src/airport_price_parser/`, `dictionaries/`, `schemas/`, `tests/fixtures/`, `examples/`
- New CLI tool available as `airport-price-parser` command
- New JSON schemas for raw extraction and normalized output
- Test fixtures require 2-3 sample PDF files with ground truth annotations
- Optional: AI API integration for review/normalize modes (external dependency)
