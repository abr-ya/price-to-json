## ADDED Requirements

### Requirement: Test fixtures with ground truth
The system SHALL maintain test fixtures including sample PDFs and manually-annotated ground truth data.

#### Scenario: Fixture PDFs available
- **WHEN** tests run
- **THEN** at least 2-3 representative PDF files are available in tests/fixtures/

#### Scenario: Ground truth annotations present
- **WHEN** regression tests run
- **THEN** ground truth JSON files exist for each fixture PDF with expected extractions

### Requirement: Extraction accuracy regression tests
The system SHALL verify that changes do not degrade extraction accuracy on known documents.

#### Scenario: Price accuracy maintained
- **WHEN** code changes and regression tests run
- **THEN** extracted prices match ground truth within tolerance

#### Scenario: Aircraft mapping accuracy maintained
- **WHEN** code changes and regression tests run
- **THEN** aircraft-price associations match ground truth exactly

### Requirement: Table structure regression tests
The system SHALL verify that table structure detection remains consistent across changes.

#### Scenario: Row count consistent
- **WHEN** regression tests run
- **THEN** number of extracted rows matches ground truth

#### Scenario: Column count consistent
- **WHEN** regression tests run
- **THEN** number of extracted columns matches ground truth

### Requirement: Quality score stability tests
The system SHALL verify that quality assessments remain consistent or improve, not regress.

#### Scenario: Status distribution tracked
- **WHEN** regression tests run
- **THEN** count of accepted/review_recommended/review_required items is compared to baseline

#### Scenario: New warnings detected
- **WHEN** code changes introduce new warnings
- **THEN** tests flag unexpected warning types

### Requirement: Schema validation tests
The system SHALL verify that all output JSON conforms to defined schemas.

#### Scenario: Raw JSON schema validation
- **WHEN** raw JSON is generated
- **THEN** automated tests validate it against raw-extraction.schema.json

#### Scenario: Normalized JSON schema validation
- **WHEN** normalized JSON is generated
- **THEN** automated tests validate it against airport-price-list.schema.json

### Requirement: Performance baseline tests
The system SHALL track processing time per page to detect performance regressions.

#### Scenario: Extraction speed measured
- **WHEN** regression tests run
- **THEN** processing time per page is measured and compared to baseline

#### Scenario: Slowdown detected
- **WHEN** processing time increases significantly
- **THEN** tests warn about performance regression

### Requirement: CI/CD integration
The system SHALL integrate regression tests into continuous integration pipeline.

#### Scenario: Tests run on commit
- **WHEN** code is pushed to repository
- **THEN** CI pipeline runs full regression test suite

#### Scenario: Test failures block merge
- **WHEN** regression tests fail
- **THEN** pull request cannot be merged until fixed

### Requirement: Regression report generation
The system SHALL generate detailed reports comparing current extraction to ground truth.

#### Scenario: Diff report created
- **WHEN** regression tests complete
- **THEN** report shows line-by-line differences between extracted and expected data

#### Scenario: Summary metrics displayed
- **WHEN** regression report is viewed
- **THEN** it includes overall accuracy percentage and breakdown by validation type
