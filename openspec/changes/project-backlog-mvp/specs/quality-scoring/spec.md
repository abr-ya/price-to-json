## ADDED Requirements

### Requirement: Three-tier quality status system
The system SHALL assign one of three quality statuses to each extracted item: accepted, review_recommended, or review_required.

#### Scenario: Accepted status assigned
- **WHEN** all validation rules pass with high confidence
- **THEN** item status is "accepted" and no review needed

#### Scenario: Review recommended assigned
- **WHEN** extraction likely correct but has minor uncertainty
- **THEN** item status is "review_recommended" with specific reasons

#### Scenario: Review required assigned
- **WHEN** critical validation fails or high uncertainty detected
- **THEN** item status is "review_required" with specific reasons

### Requirement: Confidence scoring
The system SHALL calculate confidence scores for extracted items based on validation results.

#### Scenario: High confidence score
- **WHEN** all validations pass without corrections
- **THEN** confidence score is 0.90-1.00

#### Scenario: Medium confidence score
- **WHEN** minor corrections applied or unknown names flagged
- **THEN** confidence score is 0.60-0.89

#### Scenario: Low confidence score
- **WHEN** multiple issues detected or critical validation fails
- **THEN** confidence score is 0.00-0.59

### Requirement: Review reason tracking
The system SHALL record specific reasons why items require or recommend review.

#### Scenario: Multiple reasons captured
- **WHEN** item has multiple quality issues
- **THEN** review_reasons array includes all applicable reason codes

#### Scenario: Reason codes standardized
- **WHEN** review reason is added
- **THEN** it uses standardized code from defined list (e.g., "low_ocr_confidence", "ocr_character_replacement", "column_count_mismatch")

### Requirement: Validation rule results aggregation
The system SHALL aggregate results from all validation rules (price, aircraft, table structure) into overall quality assessment.

#### Scenario: All rules contribute to score
- **WHEN** quality score is calculated
- **THEN** it considers results from price validation, aircraft validation, and table structure validation

#### Scenario: Critical failures override
- **WHEN** any critical validation fails
- **THEN** status is review_required regardless of other scores

### Requirement: Quality metadata in output
The system SHALL include quality information with each extracted item in normalized JSON.

#### Scenario: Quality block present
- **WHEN** normalized JSON is generated
- **THEN** each item includes quality object with status, confidence, and review_reasons

#### Scenario: Quality summary in document
- **WHEN** full document extraction completes
- **THEN** output includes summary of quality distribution (count by status)
