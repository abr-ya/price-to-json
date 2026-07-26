## ADDED Requirements

### Requirement: AI mode selection
The system SHALL support three AI modes: off, review, and normalize, selectable via CLI flag.

#### Scenario: Off mode (default)
- **WHEN** --ai-mode=off or no flag specified
- **THEN** system performs extraction without any AI API calls

#### Scenario: Review mode enabled
- **WHEN** --ai-mode=review
- **THEN** system sends only disputed items to AI for review suggestions

#### Scenario: Normalize mode enabled
- **WHEN** --ai-mode=normalize
- **THEN** system sends service/aircraft names to AI for normalization only

### Requirement: AI review of disputed items
The system SHALL send items with review_required status to AI for correction suggestions, without automatic acceptance.

#### Scenario: Disputed item sent to AI
- **WHEN** item has review_required status and AI review mode active
- **THEN** system sends table context, problematic row, parser result, and problem description to AI

#### Scenario: AI suggestion captured
- **WHEN** AI responds with suggestion
- **THEN** system adds ai_suggestion field without modifying original extraction

#### Scenario: AI review flagged in output
- **WHEN** AI provides suggestion
- **THEN** item includes reviewed_by_ai: true and accepted_automatically: false

### Requirement: AI normalization of names
The system SHALL use AI to normalize service and aircraft names to standardized identifiers.

#### Scenario: Service name normalized
- **WHEN** normalize mode active and service extracted
- **THEN** AI converts raw name like "Обслуживание пассажиров при вылете" to "passenger_departure_handling"

#### Scenario: Aircraft name normalized
- **WHEN** normalize mode active and aircraft extracted
- **THEN** AI converts variants to canonical form

#### Scenario: Normalization preserves raw values
- **WHEN** AI normalization applied
- **THEN** output includes both raw_name and normalized_name

### Requirement: AI cannot modify core mappings
The system SHALL never allow AI to change aircraft-price associations determined by table structure.

#### Scenario: Mapping authority preserved
- **WHEN** AI mode is active
- **THEN** AI cannot reassign which price belongs to which aircraft

#### Scenario: AI suggestions limited to corrections
- **WHEN** AI reviews item
- **THEN** it can only suggest corrections to OCR errors or ambiguous values, not reassign relationships

### Requirement: Audit trail for AI operations
The system SHALL log all AI interactions including prompts, responses, and application decisions.

#### Scenario: AI calls logged
- **WHEN** AI API is invoked
- **THEN** system logs request payload, response, and timestamp

#### Scenario: AI mode recorded in output
- **WHEN** extraction completes with AI mode active
- **THEN** normalized JSON metadata includes AI mode used and API version

### Requirement: AI failure handling
The system SHALL gracefully handle AI API failures without blocking extraction.

#### Scenario: AI unavailable fallback
- **WHEN** AI API call fails
- **THEN** system continues with original extraction and logs warning

#### Scenario: Timeout handling
- **WHEN** AI API call exceeds timeout
- **THEN** system abandons AI suggestion and uses original extraction
