## ADDED Requirements

### Requirement: Extract command
The system SHALL provide an extract command that processes PDF files and produces JSON output.

#### Scenario: Basic extraction
- **WHEN** user runs `airport-price-parser extract input.pdf`
- **THEN** system processes PDF and outputs raw and normalized JSON

#### Scenario: Page selection
- **WHEN** user specifies `--pages 3-5`
- **THEN** system processes only pages 3, 4, and 5

#### Scenario: Output directory specification
- **WHEN** user specifies `--output ./results`
- **THEN** system writes output files to ./results directory

### Requirement: Extractor engine selection
The system SHALL allow users to choose OCR engine via CLI flag.

#### Scenario: Specific engine selected
- **WHEN** user specifies `--extractor docling`
- **THEN** system uses Docling as extraction engine

#### Scenario: Auto engine selection
- **WHEN** user specifies `--extractor auto`
- **THEN** system selects best engine based on page characteristics

### Requirement: AI mode selection
The system SHALL allow users to enable AI features via CLI flag.

#### Scenario: AI mode specified
- **WHEN** user specifies `--ai-mode review`
- **THEN** system enables AI review of disputed items

#### Scenario: Default AI mode
- **WHEN** no --ai-mode flag provided
- **THEN** system defaults to off mode (no AI)

### Requirement: Language specification
The system SHALL accept language hint for OCR optimization.

#### Scenario: Language specified
- **WHEN** user specifies `--language ru`
- **THEN** OCR engines optimize for Russian/Cyrillic text

### Requirement: Compare command
The system SHALL provide a compare command to evaluate results from different extractors.

#### Scenario: Comparison report generated
- **WHEN** user runs `airport-price-parser compare output1/ output2/`
- **THEN** system produces comparison showing differences in extracted items

#### Scenario: Accuracy metrics displayed
- **WHEN** comparison includes ground truth
- **THEN** report shows accuracy percentages for each extractor

### Requirement: Validate command
The system SHALL provide a validate command to check JSON output against schemas.

#### Scenario: Schema validation performed
- **WHEN** user runs `airport-price-parser validate output.json`
- **THEN** system validates against appropriate schema and reports errors

### Requirement: Progress feedback
The system SHALL display progress information during long-running extractions.

#### Scenario: Page progress shown
- **WHEN** extraction processes multi-page PDF
- **THEN** CLI displays current page number and percentage complete

#### Scenario: Processing stage indicated
- **WHEN** extraction runs
- **THEN** CLI shows current stage (preprocessing, extraction, validation, output)

### Requirement: Error reporting
The system SHALL provide clear error messages for common failure scenarios.

#### Scenario: File not found error
- **WHEN** specified PDF does not exist
- **THEN** CLI displays clear error message with file path

#### Scenario: Invalid page range error
- **WHEN** user specifies invalid page range
- **THEN** CLI displays error explaining valid format

### Requirement: Output format options
The system SHALL support multiple output format options.

#### Scenario: Pretty-printed JSON
- **WHEN** user specifies `--format pretty`
- **THEN** output JSON is indented and human-readable

#### Scenario: Compact JSON
- **WHEN** user specifies `--format compact`
- **THEN** output JSON is single-line for minimal file size
