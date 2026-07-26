## ADDED Requirements

### Requirement: Numeric value extraction
The system SHALL extract numeric values from price cells, handling various formats including spaces, commas, and decimal separators.

#### Scenario: Price with space separators parsed
- **WHEN** cell contains "4 500,00"
- **THEN** system extracts numeric value 4500.00

#### Scenario: Price with comma decimal separator parsed
- **WHEN** cell contains "5200,50"
- **THEN** system extracts numeric value 5200.50

### Requirement: OCR error detection in prices
The system SHALL detect common OCR character substitutions in numeric contexts (O/0, I/1, З/3, S/5).

#### Scenario: Letter O detected in number
- **WHEN** cell contains "45O0" in numeric context
- **THEN** system identifies potential OCR error O→0

#### Scenario: Letter I detected in number
- **WHEN** cell contains "I500" in numeric context
- **THEN** system identifies potential OCR error I→1

#### Scenario: Cyrillic З detected in number
- **WHEN** cell contains "З000" in numeric context
- **THEN** system identifies potential OCR error З→3

### Requirement: OCR correction tracking
The system SHALL record all automatic OCR corrections with original values and applied rules.

#### Scenario: Correction logged
- **WHEN** system corrects "45O0" to 4500
- **THEN** output includes correction record: {"from": "O", "to": "0", "rule": "numeric_context"}

#### Scenario: Review flag set for corrections
- **WHEN** OCR correction is applied
- **THEN** quality status is set to review_required or review_recommended

### Requirement: Price range validation
The system SHALL validate that prices fall within reasonable ranges (greater than zero, reasonable maximum).

#### Scenario: Zero price flagged
- **WHEN** extracted price is 0
- **THEN** system flags for review with reason "zero_price"

#### Scenario: Negative price rejected
- **WHEN** extracted price is negative
- **THEN** system flags for review with reason "negative_price"

#### Scenario: Extremely large price flagged
- **WHEN** extracted price exceeds reasonable threshold (e.g., 10,000,000)
- **THEN** system flags for review with reason "unusually_high_price"

### Requirement: Decimal place validation
The system SHALL validate that prices have acceptable decimal precision.

#### Scenario: Standard decimal places accepted
- **WHEN** price has 0-2 decimal places
- **THEN** system accepts value without warning

#### Scenario: Excessive decimal places flagged
- **WHEN** price has more than 2 decimal places
- **THEN** system flags for review with reason "unusual_precision"

### Requirement: Currency detection
The system SHALL identify currency indicators in price cells or table headers.

#### Scenario: RUB currency detected
- **WHEN** cell or header contains "руб.", "RUB", or "₽"
- **THEN** system sets currency to RUB

#### Scenario: Default currency applied
- **WHEN** no explicit currency indicator found
- **THEN** system applies document default currency with confidence flag
