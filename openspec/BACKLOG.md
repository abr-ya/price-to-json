# MVP Implementation Backlog

**Last Updated:** 2026-07-26  
**Status:** Planning  
**Target:** CLI MVP v0.1.0

This document defines the implementation sequence for the airport price list parser MVP. Each feature is a separate OpenSpec change with its own branch, artifacts, and archive cycle.

---

## Implementation Strategy

- **Incremental delivery**: Each feature produces working, testable code
- **Independent branches**: One feature per branch (feature/*)
- **Archive after completion**: Specs move to openspec/specs/ when feature is done
- **Dependencies respected**: Features build on prior work
- **Flexibility**: AI and polish phases can be adjusted based on progress

---

## Feature Sequence

### ✅ 0. Meta-Planning (COMPLETED)

**Change:** `project-backlog-mvp`  
**Status:** Complete (artifacts created, not implemented)  
**Purpose:** Overall architecture, design decisions, complete task breakdown  
**Outcome:** This backlog document + detailed specs for reference

---

### 🔲 1. Project Foundation

**Change:** `project-foundation`  
**Branch:** `feature/project-foundation`  
**Dependencies:** None  
**Corresponds to:** Phases 0-1 from meta-plan

**Scope:**
- Python package structure (src-layout, pyproject.toml)
- Core dependencies (Docling, PaddleOCR, OCRmyPDF, Typer, Pydantic, pytest)
- Optional dependency split so lightweight setup works without large OCR/ML packages; prompt developers to install OCR extras only when needed
- Development environment (pre-commit, linters, type checking)
- Directory structure (domain/, extractors/, parsing/, validation/, etc.)
- Initial dictionaries (aircraft.json with ~20 common models)
- JSON schemas (raw-extraction, airport-price-list)
- Test fixtures directory structure

**Deliverables:**
- Installable package (`pip install -e .`)
- Lightweight development install (`pip install -e ".[dev]"`) that does not require OCR/ML packages
- 2-3 sample PDF files in tests/fixtures/
- 4-6 pages manually annotated with ground truth
- Document analysis in docs/document-analysis.md
- Working development environment

**Acceptance:**
- `pytest` runs (even if no tests yet)
- Package imports successfully
- Ground truth files validate against schema
- Development tools configured and passing

---

### 🔲 2. OCR Benchmark Framework

**Change:** `ocr-benchmark`  
**Branch:** `feature/ocr-benchmark`  
**Dependencies:** project-foundation  
**Corresponds to:** Phase 2 from meta-plan

**Scope:**
- Base extractor interface
- Docling, PaddleOCR, native PDF extractor wrappers
- Benchmark runner comparing engines against ground truth
- Accuracy metrics (row/column detection, price-to-aircraft mapping)
- Benchmark report generator

**Deliverables:**
- Working extractors for all 3 engines
- Benchmark script that runs on test fixtures
- Accuracy report showing which engine performs best
- Documented recommendation: primary_extractor + fallback_extractor

**Acceptance:**
- All extractors produce raw JSON for test fixtures
- Benchmark quantifies accuracy differences
- Clear winner identified for primary role

---

### 🔲 3. PDF Preprocessing Pipeline

**Change:** `pdf-preprocessing-pipeline`  
**Branch:** `feature/pdf-preprocessing`  
**Dependencies:** ocr-benchmark  
**Corresponds to:** Phase 3 from meta-plan

**Scope:**
- Page type detection (electronic vs scanned)
- Rotation detection and correction
- Deskewing, contrast enhancement, noise reduction
- Page rendering to images at 300 DPI
- Pipeline orchestration based on page characteristics

**Deliverables:**
- Preprocessing modules that improve OCR accuracy
- Before/after accuracy comparison on test fixtures
- Logging of all transformations applied

**Acceptance:**
- OCR accuracy improves on preprocessed pages
- Pipeline handles electronic, scanned, and mixed pages
- Preprocessing parameters logged for reproducibility

---

### 🔲 4. Table Extraction Core

**Change:** `table-extraction-core`  
**Branch:** `feature/table-extraction`  
**Dependencies:** pdf-preprocessing-pipeline  
**Corresponds to:** Phases 4-5 from meta-plan

**Scope:**
- Domain models (Document, Table, Service, Aircraft, Price, Quality)
- Table boundary detection
- Row/column extraction, merged cell handling
- Header row identification
- Cell content extraction with normalization
- Raw JSON output generation

**Deliverables:**
- Pydantic domain models with validation
- Extractor produces raw JSON matching schema
- Raw JSON includes tables as 2D arrays with metadata

**Acceptance:**
- Raw JSON validates against raw-extraction.schema.json
- Table structure matches ground truth (rows, columns, merged cells)
- Integration tests pass for all fixture PDFs

---

### 🔲 5. Aircraft-Price Mapper ⚠️ CRITICAL

**Change:** `aircraft-price-mapper`  
**Branch:** `feature/aircraft-price-mapper`  
**Dependencies:** table-extraction-core  
**Corresponds to:** Phase 6 from meta-plan

**Scope:**
- Table orientation detection (aircraft in rows vs columns)
- Service and aircraft identification from structure
- Price-to-aircraft mapping preserving table semantics
- Source coordinate tracking
- Grouped aircraft parsing (comma-separated, ranges)
- Weight category detection
- Mapping validation and ambiguity detection

**Deliverables:**
- Mapper module that creates explicit service+aircraft+price associations
- 100% accuracy on test fixture mappings
- Warnings for ambiguous cases

**Acceptance:**
- Every price has exactly one clear aircraft association
- Mappings match ground truth exactly (zero errors tolerated)
- Source coordinates allow tracing back to original table cells
- Extensive unit tests cover all table orientations

**Notes:**
- This is the highest-value, highest-risk component
- Requires extra testing and validation
- May need multiple iterations to handle edge cases

---

### 🔲 6. Validation and Quality System

**Change:** `validation-and-quality`  
**Branch:** `feature/validation-quality`  
**Dependencies:** aircraft-price-mapper  
**Corresponds to:** Phases 7-9 from meta-plan

**Scope:**
- Price validation (numeric extraction, OCR error detection, range validation)
- Aircraft dictionary with spelling variants and fuzzy matching
- Quality scoring system (accepted/review_recommended/review_required)
- Confidence calculation and review reason tracking
- Validation rule aggregation

**Deliverables:**
- Price validator detecting OCR errors (O/0, I/1, З/3)
- Aircraft dictionary with normalization
- Quality scores assigned to all extracted items
- Review reasons documented for flagged items

**Acceptance:**
- Price OCR errors detected and flagged correctly
- Aircraft name variants normalized to canonical forms
- Quality statuses assigned consistently
- High-quality items accepted automatically, problematic items flagged

---

### 🔲 7. Normalized Output

**Change:** `normalized-output`  
**Branch:** `feature/normalized-output`  
**Dependencies:** validation-and-quality  
**Corresponds to:** Phase 10 from meta-plan

**Scope:**
- Normalized JSON generation (flat item array)
- Both raw and normalized values preserved
- Source coordinate tracking per item
- Document and price list metadata
- Schema version field
- Warnings collection

**Deliverables:**
- Normalized JSON matching airport-price-list.schema.json
- End-to-end extraction: PDF → raw JSON → normalized JSON
- Both output levels validated against schemas

**Acceptance:**
- Normalized JSON validates against schema
- Each item includes service, aircraft, price, billing, source, quality
- Traceability from normalized items back to raw tables
- Document metadata complete

---

### 🔲 8. CLI Interface

**Change:** `cli-interface`  
**Branch:** `feature/cli-interface`  
**Dependencies:** normalized-output  
**Corresponds to:** Phase 11 from meta-plan

**Scope:**
- Typer-based CLI with commands: extract, compare, validate
- Flags: --pages, --language, --extractor, --ai-mode, --output, --format
- Progress feedback during extraction
- Error handling and clear error messages

**Deliverables:**
- Working CLI: `airport-price-parser extract input.pdf --output ./results`
- Compare command for engine comparison
- Validate command for schema checking
- User-friendly progress and error messages

**Acceptance:**
- CLI installed via package and accessible
- Extract command produces both raw and normalized JSON
- Flags work as documented
- Error messages are clear and actionable
- Integration tests for CLI commands

**Milestone:** 🎯 **Core MVP Complete** - CLI tool can extract price lists from PDFs

---

### 🔲 9. AI Integration (Optional)

**Change:** `ai-integration`  
**Branch:** `feature/ai-integration`  
**Dependencies:** cli-interface  
**Corresponds to:** Phase 12 from meta-plan  
**Priority:** Medium (can defer if needed)

**Scope:**
- AI mode configuration (off/review/normalize)
- Review mode: send disputed items for suggestions
- Normalize mode: standardize service/aircraft names
- Audit trail for AI interactions
- Graceful failure handling

**Deliverables:**
- --ai-mode flag functional
- AI suggestions captured without auto-acceptance
- reviewed_by_ai flag in output
- AI cannot modify aircraft-price mappings

**Acceptance:**
- Review mode improves handling of OCR errors
- Normalize mode produces consistent identifiers
- AI failures don't block extraction
- Audit log captures all AI interactions

---

### 🔲 10. Regression Testing Suite

**Change:** `regression-testing-suite`  
**Branch:** `feature/regression-testing`  
**Dependencies:** ai-integration (or cli-interface if AI skipped)  
**Corresponds to:** Phase 13 from meta-plan

**Scope:**
- Regression test framework
- Accuracy tests (extraction, mapping, structure)
- Schema validation tests
- Performance baseline tests
- CI/CD configuration (GitHub Actions)
- Regression report generator

**Deliverables:**
- Comprehensive test suite comparing to ground truth
- CI/CD pipeline running tests on every commit
- Test failures block PR merges
- Regression reports showing diffs and metrics

**Acceptance:**
- All tests pass on current codebase
- Performance baselines established (<10s per page)
- CI/CD configured and running
- Test coverage >80% for core modules

---

### 🔲 11. MVP Polish and Release

**Change:** `mvp-polish`  
**Branch:** `feature/mvp-polish`  
**Dependencies:** regression-testing-suite  
**Corresponds to:** Phases 14-15 from meta-plan

**Scope:**
- Comprehensive README with installation and usage
- Examples directory with sample commands and outputs
- CLI documentation with all commands and flags
- Schema documentation
- Troubleshooting guide
- API documentation for programmatic usage
- Final testing and validation
- Release preparation (v0.1.0)

**Deliverables:**
- Complete documentation
- Usage examples
- Release checklist
- v0.1.0 release artifacts

**Acceptance:**
- Documentation complete and reviewed
- Examples work as documented
- All regression tests passing
- Extraction accuracy >90% on test set
- Ready for production use

**Milestone:** 🎉 **MVP v0.1.0 Released**

---

## Progress Tracking

| # | Feature | Status | Branch | Completed |
|---|---------|--------|--------|-----------|
| 0 | Meta-Planning | ✅ Complete | - | 2026-07-26 |
| 1 | Project Foundation | 🔲 Not Started | feature/project-foundation | - |
| 2 | OCR Benchmark | 🔲 Not Started | feature/ocr-benchmark | - |
| 3 | PDF Preprocessing | 🔲 Not Started | feature/pdf-preprocessing | - |
| 4 | Table Extraction | 🔲 Not Started | feature/table-extraction | - |
| 5 | Aircraft-Price Mapper | 🔲 Not Started | feature/aircraft-price-mapper | - |
| 6 | Validation & Quality | 🔲 Not Started | feature/validation-quality | - |
| 7 | Normalized Output | 🔲 Not Started | feature/normalized-output | - |
| 8 | CLI Interface | 🔲 Not Started | feature/cli-interface | - |
| 9 | AI Integration | 🔲 Not Started | feature/ai-integration | - |
| 10 | Regression Testing | 🔲 Not Started | feature/regression-testing | - |
| 11 | MVP Polish | 🔲 Not Started | feature/mvp-polish | - |

---

## Next Steps

1. Review and approve this backlog structure
2. Create first feature: `/opsx:propose project-foundation`
3. Implement foundation tasks
4. Archive foundation change: `/opsx:archive project-foundation`
5. Move to next feature in sequence

---

## Notes

- **Critical Path:** Features 1-8 form the core MVP; 9 is optional
- **Blocker Risk:** Feature 5 (aircraft-price mapper) is most complex; budget extra time
- **Flexibility:** Can defer AI integration (feature 9) to post-MVP
- **Dependencies:** Respect sequence; each feature builds on previous work
- **Testing:** Each feature should include tests before archive
