## ADDED Requirements

### Requirement: Table orientation detection
The system SHALL determine whether aircraft are listed in rows or columns relative to services.

#### Scenario: Aircraft in columns detected
- **WHEN** table has aircraft names in column headers
- **THEN** system identifies orientation as aircraft-in-columns and services in rows

#### Scenario: Aircraft in rows detected
- **WHEN** table has aircraft names in first column
- **THEN** system identifies orientation as aircraft-in-rows and services in columns

### Requirement: Service and aircraft identification
The system SHALL distinguish service names from aircraft names in table headers and labels.

#### Scenario: Service names identified
- **WHEN** table is analyzed
- **THEN** system identifies cells containing service descriptions

#### Scenario: Aircraft names identified
- **WHEN** table headers are analyzed
- **THEN** system identifies cells containing aircraft model names or categories

### Requirement: Price-to-aircraft mapping preservation
The system SHALL create explicit mappings between each price and its corresponding aircraft model, preserving table intersection semantics.

#### Scenario: Single price mapped to single aircraft
- **WHEN** price appears at service row and aircraft column intersection
- **THEN** system creates mapping: service + aircraft + price

#### Scenario: Price position tracked
- **WHEN** mapping is created
- **THEN** system records source table, row, and column coordinates

### Requirement: Grouped aircraft handling
The system SHALL parse cells containing multiple aircraft models separated by commas or other delimiters.

#### Scenario: Comma-separated aircraft parsed
- **WHEN** cell contains "An-24, An-26, Yak-40"
- **THEN** system extracts three aircraft models and maps price to all three

#### Scenario: Range notation parsed
- **WHEN** cell contains "Tu-134 - Tu-154"
- **THEN** system preserves original text and identifies as aircraft group

### Requirement: Weight category detection
The system SHALL identify and preserve weight-based aircraft categories without inventing specific models.

#### Scenario: Weight category recognized
- **WHEN** cell contains "Aircraft up to 20 tons"
- **THEN** system creates mapping with category constraint, not specific models

#### Scenario: Category preserved in output
- **WHEN** weight category is mapped
- **THEN** output includes raw category text and parsed weight constraint

### Requirement: Mapping validation
The system SHALL validate that each price has exactly one clear aircraft association.

#### Scenario: Ambiguous mapping flagged
- **WHEN** table structure makes aircraft-price association unclear
- **THEN** system flags mapping as requiring review

#### Scenario: Missing aircraft flagged
- **WHEN** price cell has no corresponding aircraft header
- **THEN** system creates warning and marks item for review

### Requirement: Multi-row service handling
The system SHALL handle services described across multiple rows with single aircraft-price relationship.

#### Scenario: Merged service cell processed
- **WHEN** service spans multiple rows with same aircraft-price structure
- **THEN** system associates service description with all relevant price mappings
