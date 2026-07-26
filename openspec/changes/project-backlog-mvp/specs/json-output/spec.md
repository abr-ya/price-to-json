## ADDED Requirements

### Requirement: Two-level JSON structure
The system SHALL produce two separate JSON outputs: raw extraction result and normalized price list.

#### Scenario: Raw JSON generated
- **WHEN** extraction completes
- **THEN** raw JSON contains document structure with pages, tables, and rows as 2D arrays

#### Scenario: Normalized JSON generated
- **WHEN** processing completes
- **THEN** normalized JSON contains flat array of price list items with quality metadata

### Requirement: Raw extraction JSON format
The system SHALL output raw extraction JSON preserving original document structure without interpretation.

#### Scenario: Table structure preserved
- **WHEN** raw JSON is examined
- **THEN** it contains exact table structure with row/column arrays matching original

#### Scenario: No semantic interpretation in raw JSON
- **WHEN** raw JSON is generated
- **THEN** it contains cell text without identifying services, aircraft, or prices

#### Scenario: Extractor metadata included
- **WHEN** raw JSON is created
- **THEN** it includes extractor name, version, timestamp, and processing parameters

### Requirement: Normalized JSON format
The system SHALL output normalized JSON with flat item array, each containing service, aircraft, price, billing, source, and quality.

#### Scenario: Item structure complete
- **WHEN** normalized JSON item is examined
- **THEN** it includes service object, aircraft object, price object, billing object, source coordinates, and quality assessment

#### Scenario: Raw values preserved alongside normalized
- **WHEN** normalization occurs
- **THEN** output includes both raw_name/raw_value and normalized fields

### Requirement: Source coordinate tracking
The system SHALL track source location (page, table, row, column) for each extracted item.

#### Scenario: Source coordinates included
- **WHEN** item is extracted from table
- **THEN** normalized JSON includes source: {page, table, row, column}

#### Scenario: Traceability to raw JSON
- **WHEN** source coordinates are provided
- **THEN** they allow locating original cell in raw JSON

### Requirement: Schema versioning
The system SHALL include schema version in normalized JSON for forward compatibility.

#### Scenario: Schema version present
- **WHEN** normalized JSON is generated
- **THEN** it includes schema_version field (e.g., "0.1.0")

#### Scenario: Version follows semantic versioning
- **WHEN** schema changes
- **THEN** version is incremented according to semantic versioning rules

### Requirement: Document metadata
The system SHALL include document-level metadata in normalized JSON.

#### Scenario: Document info captured
- **WHEN** normalized JSON is created
- **THEN** it includes document ID, filename, language, and page count

#### Scenario: Price list metadata captured
- **WHEN** available in document
- **THEN** normalized JSON includes airport name, effective date, and default currency

### Requirement: Warnings collection
The system SHALL collect and include all warnings and issues encountered during extraction.

#### Scenario: Warnings array present
- **WHEN** processing encounters issues
- **THEN** normalized JSON includes warnings array with issue descriptions

#### Scenario: Warning severity indicated
- **WHEN** warning is added
- **THEN** it includes severity level and affected location
