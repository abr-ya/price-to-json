## ADDED Requirements

### Requirement: Document structure recognition
The system SHALL analyze PDF pages and identify text blocks, tables, headers, and other structural elements.

#### Scenario: Tables identified
- **WHEN** page contains tabular data
- **THEN** system identifies table boundaries and marks them for extraction

#### Scenario: Text blocks distinguished from tables
- **WHEN** page contains both tables and paragraphs
- **THEN** system correctly separates tabular content from prose text

### Requirement: Table boundary detection
The system SHALL detect the start and end of each table on a page, handling multi-page tables.

#### Scenario: Single-page table extracted
- **WHEN** table fits on one page
- **THEN** system extracts complete table with all rows and columns

#### Scenario: Multi-page table continuation detected
- **WHEN** table spans multiple pages
- **THEN** system detects continuation and merges table parts

### Requirement: Row and column extraction
The system SHALL extract table rows and columns, preserving their structure and order.

#### Scenario: Rows extracted in correct order
- **WHEN** table is processed
- **THEN** system preserves row order from top to bottom

#### Scenario: Columns extracted with boundaries
- **WHEN** table has multiple columns
- **THEN** system identifies column boundaries and assigns cells to correct columns

### Requirement: Merged cell detection
The system SHALL detect and handle merged cells that span multiple rows or columns.

#### Scenario: Column-spanning cell detected
- **WHEN** cell spans multiple columns
- **THEN** system marks the span range and preserves cell content

#### Scenario: Row-spanning cell detected
- **WHEN** cell spans multiple rows
- **THEN** system marks the span range and associates content with all spanned rows

### Requirement: Header row identification
The system SHALL identify table header rows containing column labels.

#### Scenario: Header row detected
- **WHEN** first row contains column labels
- **THEN** system marks it as header and uses it for column identification

#### Scenario: Multi-row header handled
- **WHEN** header spans multiple rows
- **THEN** system combines header rows into single column labels

### Requirement: Cell content extraction
The system SHALL extract text content from each table cell, preserving formatting indicators.

#### Scenario: Cell text extracted
- **WHEN** cell contains text
- **THEN** system extracts text with whitespace normalized

#### Scenario: Numeric values preserved
- **WHEN** cell contains numbers
- **THEN** system preserves digits, decimal separators, and space separators

### Requirement: Raw JSON output generation
The system SHALL produce lossless JSON output representing extracted tables as 2D arrays.

#### Scenario: Table exported as JSON
- **WHEN** extraction completes
- **THEN** output includes document ID, page number, table index, and rows array

#### Scenario: Cell positions tracked
- **WHEN** cell is extracted
- **THEN** JSON includes row and column indices for traceability

#### Scenario: Extraction metadata included
- **WHEN** raw JSON is generated
- **THEN** it includes extractor name, timestamp, and confidence scores
