# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Project Overview

This is an airport price list parser project designed to extract structured pricing data from PDF documents. The goal is to accurately extract services, aircraft models, prices, and billing units from aviation service price lists (typically containing complex tables).

The project uses a **spec-driven workflow** managed by OpenSpec (v1.6.0), which means all changes follow a structured planning-to-implementation process with proposals, designs, and task breakdowns.

## Key Architecture Principles

1. **Deterministic extraction is primary**: OCR-based table extraction should be the main approach. AI assistance is optional for normalization and review of uncertain cases.

2. **Critical data linkage**: The most important output is the precise relationship between service + aircraft + price + billing unit. Never let OCR confusion break this linkage.

3. **Two-level JSON output**:
   - **Level 1 (raw)**: Direct extraction result preserving document structure (tables, rows, columns)
   - **Level 2 (normalized)**: Flattened items with quality scores and review flags

4. **Quality-first validation**: Every extracted item gets a quality status (`accepted`, `review_recommended`, `review_required`) with explicit reasons. JSON is always produced, even when uncertain.

5. **AI is optional**: Default mode (`--ai-mode off`) should work without external LLM calls. AI only used for review or normalization when explicitly enabled.

## Technology Stack (Planned)

- **Python 3.12**: Core extraction engine
- **Typer**: CLI interface
- **Docling**: Primary PDF parser with table recognition
- **PaddleOCR / PP-StructureV3**: Fallback for complex tables
- **OCRmyPDF**: Preprocessing for difficult scans
- **Pydantic**: Schema validation and data modeling
- **pytest**: Testing framework
- **Node.js / Next.js**: Future web interface (not yet implemented)

## OpenSpec Workflow Commands

This project uses OpenSpec for structured development. All workflow commands are available via Claude Code skills:

### Planning Phase

- **Propose a change**: Use `/opsx:propose <change-name>` or invoke the `openspec-propose` skill
  - Creates proposal.md (what & why)
  - Creates design.md (how)
  - Creates tasks.md (implementation steps)

- **Explore changes**: Use `/opsx:explore` to list and understand existing changes

- **Update artifacts**: Use `/opsx:update <change-name>` to modify proposals, designs, or tasks

### Implementation Phase

- **Apply changes**: Use `/opsx:apply <change-name>` or invoke the `openspec-apply-change` skill
  - Implements tasks from the change
  - Marks tasks complete as work progresses
  - Follows the design and proposal specifications

- **Sync specs**: Use `/opsx:sync <change-name>` to update reference documentation after implementation

- **Archive change**: Use `/opsx:archive <change-name>` when implementation is complete

### CLI Usage

All workflow actions use the `openspec` CLI:

```bash
# List all changes
openspec list

# Check change status
openspec status --change <name>

# Get instructions for artifacts or actions
openspec instructions <artifact-id> --change <name> --json
openspec instructions apply --change <name> --json

# Create new change
openspec new change <name>

# Archive completed change
openspec archive --change <name>
```

## Project Structure

```
price-to-json/
├── openspec/
│   ├── config.yaml          # OpenSpec configuration
│   ├── changes/             # Active changes being developed
│   │   └── archive/         # Completed changes
│   └── specs/               # Reference specifications (empty initially)
├── docs/
│   └── app-base-requirements.md  # Detailed architecture document
├── .claude/
│   ├── commands/opsx/       # OpenSpec workflow commands for Claude
│   └── skills/              # OpenSpec skills for Claude
├── .cursor/
│   ├── commands/            # Cursor IDE commands (mirrors .claude)
│   └── skills/              # Cursor IDE skills (mirrors .claude)
└── .codex/
    └── skills/              # Codex skills (mirrors .claude)
```

## Key Design Decisions

### Table Structure Recognition

The parser must handle multiple table orientations:
- Aircraft in columns, services in rows
- Aircraft in rows, services in columns
- Grouped aircraft (e.g., "Ан-24, Ан-26, Як-40")
- Weight-based categories (e.g., "Aircraft up to 20 tons")

### Quality Control Without LLM

Use deterministic rules to validate:
- Numeric values in prices (detect OCR errors like O/0, I/1)
- Column count consistency across table rows
- Aircraft names against local dictionary
- Structural integrity (headers match data rows)

### Aircraft-Price Mapping Module

Critical component that ensures prices are correctly associated with aircraft models. This is the highest-priority accuracy requirement and should never rely on guessing.

## Development Workflow

1. **Start with a proposal**: Always use `/opsx:propose <feature-name>` to plan new features
2. **Follow the design**: Implementation should match the design.md from the change
3. **Mark tasks complete**: Update tasks.md as you complete each item
4. **Validate quality**: Test with real PDF samples at each stage
5. **Archive when done**: Use `/opsx:archive` to move completed changes out of active work

## Language Context

Primary language is Russian. Price list documents, service names, and aircraft models will be in Russian. Code, comments, and technical documentation should be in English for maintainability.

## References

- Base requirements document: [docs/app-base-requirements.md](docs/app-base-requirements.md)
- OpenSpec configuration: [openspec/config.yaml](openspec/config.yaml)
