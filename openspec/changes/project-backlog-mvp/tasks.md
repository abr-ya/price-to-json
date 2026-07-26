## 1. Phase 0: Project Setup and Environment

- [ ] 1.1 Create Python package structure with src-layout (pyproject.toml, src/airport_price_parser/, tests/)
- [ ] 1.2 Configure pyproject.toml with dependencies (Docling, PaddleOCR, OCRmyPDF, PyMuPDF, Typer, Pydantic, pytest)
- [ ] 1.3 Set up development tools configuration (black, ruff, mypy, pre-commit hooks)
- [ ] 1.4 Create directory structure (domain/, extractors/, preprocessing/, parsing/, validation/, normalization/, output/)
- [ ] 1.5 Create dictionaries/ directory with initial aircraft.json (An-24, Yak-40, Tu-134, etc.)
- [ ] 1.6 Create schemas/ directory and define raw-extraction.schema.json
- [ ] 1.7 Define airport-price-list.schema.json for normalized output
- [ ] 1.8 Set up tests/fixtures/ directory structure for test PDFs and ground truth
- [ ] 1.9 Create README.md with project overview and setup instructions
- [ ] 1.10 Initialize git repository and create .gitignore for Python projects

## 2. Phase 1: Document Research and Ground Truth

- [ ] 2.1 Collect 2-3 representative airport price list PDFs with varied table structures
- [ ] 2.2 Select 4-6 characteristic pages covering different table orientations and complexities
- [ ] 2.3 Manually annotate ground truth for each page (services, aircraft, prices, mappings)
- [ ] 2.4 Create ground-truth JSON files in tests/fixtures/ directory
- [ ] 2.5 Document table structure patterns in docs/document-analysis.md
- [ ] 2.6 Expand aircraft.json dictionary with models found in sample documents
- [ ] 2.7 Create minimal billing_units.json and currencies.json dictionaries

## 3. Phase 2: OCR Benchmark Framework

- [ ] 3.1 Implement base extractor interface in extractors/base.py
- [ ] 3.2 Implement Docling extractor wrapper in extractors/docling.py
- [ ] 3.3 Implement PaddleOCR extractor wrapper in extractors/paddleocr.py
- [ ] 3.4 Implement native PDF text extractor in extractors/native_pdf.py
- [ ] 3.5 Create benchmark runner in tests/benchmark/runner.py
- [ ] 3.6 Implement ground truth comparison logic (row/column accuracy, cell matching)
- [ ] 3.7 Implement aircraft-price mapping accuracy measurement
- [ ] 3.8 Create benchmark report generator with accuracy metrics per engine
- [ ] 3.9 Run benchmark on all test fixtures and document results
- [ ] 3.10 Select and document primary_extractor and fallback_extractor based on results

## 4. Phase 3: PDF Preprocessing Pipeline

- [ ] 4.1 Implement PDF page type detector in preprocessing/pdf_detector.py (electronic vs scanned)
- [ ] 4.2 Implement page rotation detection and correction using PyMuPDF
- [ ] 4.3 Implement page deskewing using OCRmyPDF wrapper in preprocessing/ocrmypdf.py
- [ ] 4.4 Implement image quality enhancement (contrast, noise reduction)
- [ ] 4.5 Implement page renderer in preprocessing/page_renderer.py (PDF to image at 300 DPI)
- [ ] 4.6 Create preprocessing pipeline orchestrator that selects steps based on page type
- [ ] 4.7 Add preprocessing logging to track transformations applied
- [ ] 4.8 Write unit tests for preprocessing components
- [ ] 4.9 Test preprocessing on fixture PDFs and verify improved OCR accuracy

## 5. Phase 4: Core Domain Models

- [ ] 5.1 Define Document model in domain/document.py with Pydantic
- [ ] 5.2 Define Table model in domain/table.py (rows, columns, cells, merged cells)
- [ ] 5.3 Define Service model in domain/service.py (raw_name, normalized_name)
- [ ] 5.4 Define Aircraft model in domain/aircraft.py (raw_name, models, group_name, constraints)
- [ ] 5.5 Define Price model in domain/price.py (raw_value, amount, currency, corrections)
- [ ] 5.6 Define Quality model in domain/quality.py (status enum, confidence, review_reasons)
- [ ] 5.7 Define PriceListItem model combining service, aircraft, price, billing, source, quality
- [ ] 5.8 Write validation logic for all domain models using Pydantic validators
- [ ] 5.9 Write unit tests for domain model validation

## 6. Phase 5: Table Extraction Engine

- [ ] 6.1 Implement table boundary detection in parsing/table_classifier.py
- [ ] 6.2 Implement row extraction preserving order
- [ ] 6.3 Implement column boundary detection
- [ ] 6.4 Implement merged cell detection (row-spanning and column-spanning)
- [ ] 6.5 Implement header row identification in parsing/header_detector.py
- [ ] 6.6 Implement cell content extraction with whitespace normalization
- [ ] 6.7 Create raw JSON output generator in output/raw_json.py
- [ ] 6.8 Add extraction metadata (extractor name, timestamp, confidence)
- [ ] 6.9 Write integration tests comparing raw extraction to ground truth
- [ ] 6.10 Test multi-page table continuation handling

## 7. Phase 6: Aircraft-Price Mapper (Critical Component)

- [ ] 7.1 Implement table orientation detector in parsing/aircraft_price_mapper.py (aircraft in rows vs columns)
- [ ] 7.2 Implement service name identification from table structure
- [ ] 7.3 Implement aircraft name identification from headers
- [ ] 7.4 Implement price-to-aircraft mapping preserving table intersection semantics
- [ ] 7.5 Implement source coordinate tracking (page, table, row, column)
- [ ] 7.6 Implement grouped aircraft parser (comma-separated, range notation)
- [ ] 7.7 Implement weight category detection and parsing
- [ ] 7.8 Implement mapping validation (one aircraft per price, no ambiguity)
- [ ] 7.9 Create mapping ambiguity warnings when structure is unclear
- [ ] 7.10 Write extensive unit tests for all table orientations and grouping patterns
- [ ] 7.11 Test mapper against ground truth and verify 100% accuracy on test fixtures

## 8. Phase 7: Price Validation Engine

- [ ] 8.1 Implement numeric value extraction in parsing/price_parser.py (spaces, commas, decimals)
- [ ] 8.2 Implement OCR error detection for O/0, I/1, З/3, S/5 in numeric contexts
- [ ] 8.3 Implement OCR correction tracking with original values and rules applied
- [ ] 8.4 Implement price range validation (non-negative, reasonable maximum)
- [ ] 8.5 Implement decimal precision validation
- [ ] 8.6 Implement currency detection from cell content and headers
- [ ] 8.7 Create price validation rules in validation/price_rules.py
- [ ] 8.8 Write unit tests for all OCR error patterns
- [ ] 8.9 Test price validation against fixture data

## 9. Phase 8: Aircraft Dictionary and Validation

- [ ] 9.1 Load aircraft dictionary from dictionaries/aircraft.json
- [ ] 9.2 Implement aircraft name normalization in parsing/aircraft_parser.py
- [ ] 9.3 Implement fuzzy matching for OCR errors in aircraft names
- [ ] 9.4 Implement unknown aircraft flagging with review_recommended status
- [ ] 9.5 Implement weight category parsing (tons, ranges)
- [ ] 9.6 Create aircraft validation rules
- [ ] 9.7 Implement dictionary version tracking
- [ ] 9.8 Write unit tests for normalization and fuzzy matching
- [ ] 9.9 Test with various Cyrillic and Latin spelling variants

## 10. Phase 9: Quality Scoring System

- [ ] 10.1 Define quality status enum (accepted, review_recommended, review_required) in domain/quality.py
- [ ] 10.2 Implement confidence score calculation in validation/quality_score.py
- [ ] 10.3 Implement review reason code standardization
- [ ] 10.4 Implement validation rule aggregation from price, aircraft, and table validations
- [ ] 10.5 Implement critical failure override logic (review_required on any critical failure)
- [ ] 10.6 Create quality summary aggregation for full documents
- [ ] 10.7 Write unit tests for quality scoring scenarios
- [ ] 10.8 Test quality scoring against fixtures and verify status assignments

## 11. Phase 10: Normalized JSON Output

- [ ] 11.1 Implement normalized JSON generator in output/normalized_json.py
- [ ] 11.2 Create flat PriceListItem array from table mappings
- [ ] 11.3 Include both raw and normalized values for all fields
- [ ] 11.4 Add source coordinate tracking to each item
- [ ] 11.5 Include quality metadata (status, confidence, review_reasons)
- [ ] 11.6 Add document-level metadata (ID, filename, language, page count)
- [ ] 11.7 Add price list metadata (airport name, effective date, default currency)
- [ ] 11.8 Implement schema version field (start with "0.1.0")
- [ ] 11.9 Collect and include warnings array
- [ ] 11.10 Validate output against airport-price-list.schema.json
- [ ] 11.11 Write integration tests for end-to-end extraction to normalized JSON

## 12. Phase 11: CLI Interface

- [ ] 12.1 Create CLI entry point using Typer in cli.py
- [ ] 12.2 Implement extract command with PDF input parameter
- [ ] 12.3 Add --pages flag for page range selection
- [ ] 12.4 Add --language flag (default: ru)
- [ ] 12.5 Add --extractor flag (docling, paddleocr, auto)
- [ ] 12.6 Add --ai-mode flag (off, review, normalize) with off as default
- [ ] 12.7 Add --output flag for output directory specification
- [ ] 12.8 Add --format flag (pretty, compact) for JSON formatting
- [ ] 12.9 Implement progress feedback (page number, stage, percentage)
- [ ] 12.10 Implement error handling and clear error messages
- [ ] 12.11 Implement compare command for extractor comparison
- [ ] 12.12 Implement validate command for schema validation
- [ ] 12.13 Write CLI integration tests
- [ ] 12.14 Test CLI on fixture PDFs and verify output files

## 13. Phase 12: AI Integration (Optional)

- [ ] 13.1 Create AI mode configuration in config.py
- [ ] 13.2 Implement AI client interface in normalization/ai_optional.py
- [ ] 13.3 Implement review mode: send disputed items to AI with context
- [ ] 13.4 Capture AI suggestions without auto-acceptance (reviewed_by_ai: true, accepted_automatically: false)
- [ ] 13.5 Implement normalize mode: send service/aircraft names for normalization
- [ ] 13.6 Preserve raw values alongside AI-normalized values
- [ ] 13.7 Enforce AI cannot modify aircraft-price mappings
- [ ] 13.8 Implement audit trail logging for all AI interactions
- [ ] 13.9 Implement graceful failure handling (timeout, API unavailable)
- [ ] 13.10 Add AI mode and version to output metadata
- [ ] 13.11 Write unit tests for AI integration with mocked responses
- [ ] 13.12 Test AI modes with real API calls on fixture data

## 14. Phase 13: Regression Testing Suite

- [ ] 14.1 Create regression test framework in tests/regression/
- [ ] 14.2 Implement extraction accuracy tests comparing to ground truth
- [ ] 14.3 Implement aircraft mapping accuracy tests (must be 100% on fixtures)
- [ ] 14.4 Implement table structure regression tests (row/column counts)
- [ ] 14.5 Implement quality score stability tests
- [ ] 14.6 Implement schema validation tests for all outputs
- [ ] 14.7 Implement performance baseline tests (time per page)
- [ ] 14.8 Create regression report generator showing diffs and metrics
- [ ] 14.9 Set up CI/CD configuration (GitHub Actions or equivalent)
- [ ] 14.10 Configure tests to run on every commit
- [ ] 14.11 Configure test failures to block PR merges
- [ ] 14.12 Run full regression suite and establish baselines

## 15. Phase 14: Documentation and Examples

- [ ] 15.1 Write comprehensive README.md with installation and usage
- [ ] 15.2 Create examples/ directory with sample commands
- [ ] 15.3 Add example output JSON files (raw and normalized)
- [ ] 15.4 Document CLI commands with examples
- [ ] 15.5 Document JSON schemas with field descriptions
- [ ] 15.6 Document quality status meanings and when each is assigned
- [ ] 15.7 Document OCR engine selection recommendations
- [ ] 15.8 Create troubleshooting guide for common issues
- [ ] 15.9 Document dictionary extension process
- [ ] 15.10 Add API documentation for programmatic usage

## 16. Phase 15: MVP Polish and Validation

- [ ] 16.1 Run full test suite and fix any failures
- [ ] 16.2 Run benchmark on all engines and update documentation with results
- [ ] 16.3 Test CLI on real price lists beyond fixtures
- [ ] 16.4 Verify extraction accuracy meets requirements (>90% on test set)
- [ ] 16.5 Verify quality scoring correctly identifies problematic extractions
- [ ] 16.6 Test with degraded input quality (skewed scans, low resolution)
- [ ] 16.7 Performance testing: verify <10 seconds per page
- [ ] 16.8 Review and clean up code (remove TODOs, dead code, debug prints)
- [ ] 16.9 Final documentation review and updates
- [ ] 16.10 Create release checklist and prepare v0.1.0 release
