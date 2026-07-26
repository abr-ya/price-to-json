## ADDED Requirements

### Requirement: Python package structure initialization
The system SHALL be structured as an installable Python 3.12 package using src-layout and modern Python packaging metadata.

#### Scenario: Package structure exists
- **WHEN** the repository is inspected
- **THEN** it includes `pyproject.toml`, `src/airport_price_parser/`, and `tests/`

#### Scenario: Package is installable
- **WHEN** a developer runs `pip install -e .`
- **THEN** the package installs in editable mode and exposes the configured CLI entry point

### Requirement: Development tooling configuration
The system SHALL provide repeatable local commands for tests, linting, formatting, and type checking.

#### Scenario: Tests run locally
- **WHEN** a developer runs `pytest`
- **THEN** pytest discovers the test suite and completes without configuration errors

#### Scenario: Static checks are available
- **WHEN** a developer runs the configured Ruff and type-checking commands
- **THEN** the commands validate repository Python code using settings from `pyproject.toml`

### Requirement: Optional OCR dependency installation
The system SHALL separate lightweight foundation dependencies from large OCR and machine learning dependencies.

#### Scenario: Lightweight development install
- **WHEN** a developer installs the project with `.venv/bin/python -m pip install -e ".[dev]"`
- **THEN** the install includes CLI, schema, test, lint, and type-check tooling without requiring OCR engines or PyTorch-sized packages

#### Scenario: OCR install is explicit
- **WHEN** a developer needs OCR benchmark or extraction-quality work
- **THEN** they can install OCR dependencies with `.venv/bin/python -m pip install -e ".[ocr]"`

#### Scenario: Install preflight explains cost
- **WHEN** a developer runs the install preflight before installing optional extras
- **THEN** it shows the resolved packages, best-effort wheel size estimates, largest expected downloads, and requires an explicit profile plus confirmation before running pip install

### Requirement: Project module organization
The system SHALL organize application code into modules that match the planned extraction pipeline.

#### Scenario: Planned subpackages exist
- **WHEN** `src/airport_price_parser/` is inspected
- **THEN** it contains package areas for domain objects, extractors, preprocessing, parsing, validation, normalization, and output generation

### Requirement: Baseline schemas and dictionaries
The system SHALL include initial JSON schemas and domain dictionaries needed by later parser features.

#### Scenario: JSON schemas exist
- **WHEN** the repository is inspected
- **THEN** schemas exist for raw extraction output and normalized airport price list output

#### Scenario: Seed dictionaries exist
- **WHEN** the repository is inspected
- **THEN** dictionaries exist for aircraft, billing units, and currencies

### Requirement: Fixture workspace
The system SHALL define a test fixture workspace for real PDFs, selected sample pages, manually annotated ground truth, and expected outputs.

#### Scenario: Fixture layout exists
- **WHEN** `tests/fixtures/` is inspected
- **THEN** it contains documented locations for source PDFs, page selections, ground-truth annotations, and expected outputs
