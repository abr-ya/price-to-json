## ADDED Requirements

### Requirement: OCR engine comparison framework
The system SHALL provide a framework to evaluate multiple OCR engines (Docling, PaddleOCR, native PDF text extraction) against ground truth data.

#### Scenario: Multiple engines tested
- **WHEN** benchmark runs on test PDFs
- **THEN** all configured engines process the same pages and produce comparable output

#### Scenario: Benchmark results captured
- **WHEN** benchmark completes
- **THEN** results include accuracy metrics for each engine saved in structured format

### Requirement: Table structure accuracy measurement
The system SHALL measure how accurately each OCR engine identifies table rows, columns, and cell boundaries.

#### Scenario: Row detection accuracy measured
- **WHEN** benchmark compares OCR output to ground truth
- **THEN** it reports percentage of correctly identified rows per table

#### Scenario: Column detection accuracy measured
- **WHEN** benchmark compares OCR output to ground truth
- **THEN** it reports percentage of correctly identified columns per table

#### Scenario: Cell boundary accuracy measured
- **WHEN** benchmark evaluates merged cells
- **THEN** it reports whether merged cells are correctly detected

### Requirement: Aircraft-price mapping accuracy measurement
The system SHALL measure whether prices are correctly associated with their corresponding aircraft models.

#### Scenario: Price-to-aircraft mapping validated
- **WHEN** benchmark checks extracted items against ground truth
- **THEN** it reports percentage of prices correctly mapped to aircraft

#### Scenario: Misalignment detection
- **WHEN** OCR shifts columns or rows
- **THEN** benchmark identifies and reports misaligned mappings

### Requirement: Primary and fallback extractor selection
The system SHALL recommend primary and fallback extractors based on benchmark results.

#### Scenario: Engine ranking provided
- **WHEN** benchmark completes
- **THEN** engines are ranked by overall accuracy score

#### Scenario: Recommendations generated
- **WHEN** benchmark report is viewed
- **THEN** it includes recommended primary extractor and fallback extractor with justification

### Requirement: Ground truth data format
The system SHALL define a ground truth format that captures table structure, aircraft names, prices, and correct mappings.

#### Scenario: Ground truth schema defined
- **WHEN** annotator creates ground truth file
- **THEN** it follows documented JSON schema with tables, cells, and expected mappings

#### Scenario: Ground truth validation
- **WHEN** ground truth file is loaded
- **THEN** system validates it against schema before use in benchmark
