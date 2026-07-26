## ADDED Requirements

### Requirement: Aircraft model dictionary
The system SHALL maintain a dictionary of known aircraft models with spelling variants including Cyrillic, Latin, with/without spaces and hyphens.

#### Scenario: Aircraft name normalized
- **WHEN** extracted text is "АН-24", "AN-24", "Ан 24", or "An 24"
- **THEN** system recognizes all as "An-24"

#### Scenario: Multiple spelling variants supported
- **WHEN** dictionary is queried
- **THEN** each aircraft model has list of accepted spelling variants

### Requirement: Aircraft name validation
The system SHALL check extracted aircraft names against the dictionary and flag unknowns.

#### Scenario: Known aircraft recognized
- **WHEN** extracted name matches dictionary entry
- **THEN** system accepts without warning

#### Scenario: Unknown aircraft flagged
- **WHEN** extracted name not in dictionary
- **THEN** system flags for review with reason "aircraft_name_not_in_dictionary"

### Requirement: Fuzzy matching for OCR errors
The system SHALL apply fuzzy matching to detect aircraft names with minor OCR errors.

#### Scenario: Close match suggested
- **WHEN** extracted text is "Ан-Z4" (OCR error Z→2)
- **THEN** system suggests "Ан-24" as possible match with confidence score

### Requirement: Weight category recognition
The system SHALL recognize and preserve weight-based aircraft categories.

#### Scenario: Weight category parsed
- **WHEN** text contains "до 20 тонн" or "up to 20 tons"
- **THEN** system creates category with maximum_takeoff_weight_tons: 20

#### Scenario: Weight range parsed
- **WHEN** text contains "от 20 до 50 тонн"
- **THEN** system creates category with weight range constraint

### Requirement: Dictionary extensibility
The system SHALL allow dictionary to be extended with new aircraft models and variants.

#### Scenario: New model added
- **WHEN** administrator adds new aircraft to dictionary JSON
- **THEN** system recognizes it in subsequent extractions

#### Scenario: Dictionary version tracked
- **WHEN** dictionary is modified
- **THEN** system tracks version/date of dictionary used in extraction
