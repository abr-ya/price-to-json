# Repository Guidelines

## Project Structure & Module Organization

This repository is currently spec-first. `docs/` contains product and architecture requirements, with `docs/app-base-requirements-en.md` as the main requirements reference. `openspec/` contains the active planning workflow: `openspec/BACKLOG.md` defines the MVP sequence, `openspec/config.yaml` configures OpenSpec, and `openspec/changes/<change-name>/` stores proposals, designs, tasks, and delta specs.

Implementation is planned as a Python 3.12 CLI package. When added, use a `src/` layout for production code, `tests/` for unit and integration tests, `tests/fixtures/` for sample PDFs and ground truth JSON, and `schemas/` or a package-local equivalent for JSON schemas.

## Build, Test, and Development Commands

- `openspec list` shows active OpenSpec changes.
- `openspec status --change <name>` checks progress for one change.
- `openspec instructions apply --change <name> --json` retrieves implementation instructions.
- `openspec archive --change <name>` archives a completed change.

Use the repository-local virtual environment for all Python work: `python3.12 -m venv .venv`, `.venv/bin/python -m pip install -e ".[dev]"`, `.venv/bin/python -m pytest`, `.venv/bin/python -m ruff check .`, and `.venv/bin/python -m mypy`. Heavy OCR dependencies are optional; install them with `.venv/bin/python -m pip install -e ".[ocr]"` only when working on OCR benchmark or extraction quality.

## Coding Style & Naming Conventions

Use English for code, comments, commit messages, and technical documentation. Russian input text, service names, and aircraft aliases are domain data and should be preserved in fixtures and dictionaries. Prefer clear Python module names such as `extractors`, `preprocessing`, `mapping`, `validation`, and `output`. Use snake_case for files, functions, and variables; PascalCase for Pydantic models and classes.

Keep extraction logic deterministic by default. AI-assisted behavior must be optional and explicitly enabled.

## Testing Guidelines

Use `pytest` for all Python tests. Name tests `test_<behavior>.py` and keep fixture data under `tests/fixtures/`. For extraction features, include both raw extraction assertions and normalized output assertions. Mapping tests are critical: every price must remain traceable to its service, aircraft, billing unit, and source location.

## Commit & Pull Request Guidelines

This repository has no committed history yet, so use concise imperative commits such as `Add project foundation` or `Implement aircraft mapper tests`. For feature work, reference the OpenSpec change name in the PR description, summarize implemented tasks, list validation commands run, and call out any fixture, schema, or OCR dependency changes.

## Agent-Specific Instructions

Start by checking `openspec/BACKLOG.md` and the relevant `openspec/changes/<change-name>/tasks.md`. Keep changes narrow, update task checkboxes as work completes, and archive only after implementation and validation are done.
