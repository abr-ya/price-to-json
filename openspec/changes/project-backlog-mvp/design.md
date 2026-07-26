## Context

This is a greenfield Python project to build an airport price list parser. The parser extracts structured pricing data from PDF documents containing aviation service price lists with complex table structures. The critical requirement is preserving exact relationships between services, aircraft models, and prices that appear at table intersections.

Current state: Empty repository with OpenSpec workflow configured. The project follows a spec-driven development approach.

Key constraints:
- Primary language in PDFs is Russian (Cyrillic text)
- OCR must handle both electronic PDFs and scanned documents
- Deterministic extraction is primary; AI is optional enhancement
- Must produce valid JSON output even when uncertain (with quality flags)

## Goals / Non-Goals

**Goals:**
- Create production-ready MVP CLI tool for price list extraction
- Establish systematic development workflow from research to deployment
- Build modular architecture that supports engine swapping and AI integration
- Ensure high accuracy on critical aircraft-price mapping
- Enable iterative improvement through benchmarking and regression testing

**Non-Goals:**
- Web interface (deferred to post-MVP)
- Real-time processing or API service (CLI only for MVP)
- Multi-language support beyond Russian (can be added later)
- Custom OCR engine development (use existing tools)
- Automatic price normalization across airports (per-document only)

## Decisions

### 1. Development Phases: Research → Foundation → Core → Polish

**Decision**: Structure backlog into 4 sequential phases matching the requirements document stages 0-8.

**Rationale**: This mirrors the natural learning-to-production progression. Early phases validate assumptions (OCR engine choice, table structure patterns) before committing to implementation. Each phase delivers testable artifacts.

**Alternatives considered**:
- Feature-first approach (e.g., build table extraction before benchmarking): Risk of choosing wrong OCR engine and rebuilding
- All-at-once development: No feedback loops; harder to course-correct

### 2. OCR Engine Strategy: Pluggable with Primary/Fallback

**Decision**: Build abstraction layer supporting multiple engines (Docling primary, PaddleOCR fallback, OCRmyPDF preprocessing). Select engines based on benchmark results, not assumptions.

**Rationale**: Requirements document shows no single engine handles all cases. Real documents will vary in quality. Pluggable design allows per-page engine selection.

**Alternatives considered**:
- Single engine (Docling only): Simpler but fails on complex tables
- Always run multiple engines and vote: Too slow for MVP; can add post-MVP

### 3. JSON Output: Two-Level with Lossless Raw Layer

**Decision**: Always output raw extraction JSON (tables as 2D arrays) plus normalized JSON (flat items with quality scores). Keep both.

**Rationale**: Raw layer enables rule refinement without re-running OCR. Normalized layer is user-facing. Separation allows independent iteration.

**Alternatives considered**:
- Single normalized output: Loses diagnostic information; harder to debug OCR errors
- Raw only: Requires users to normalize; defeats purpose

### 4. Aircraft-Price Mapping: Dedicated Module, Not Generic Table Parser

**Decision**: Create specialized `aircraft_price_mapper` module that understands aviation price list semantics (aircraft in rows vs columns, weight categories, grouped models).

**Rationale**: This is the highest-value, highest-risk component per requirements. Generic table parsing loses semantic relationships. Domain-specific logic is essential.

**Alternatives considered**:
- LLM-based mapping: Breaks "deterministic primary" principle; expensive; unpredictable
- Generic table-to-JSON: Can't distinguish service names from aircraft names reliably

### 5. Quality System: Three-Tier Status, Never Fail Extraction

**Decision**: Use `accepted` / `review_recommended` / `review_required` statuses. Always produce JSON with quality metadata, never throw errors on uncertain data.

**Rationale**: Users need output even when OCR confidence is low. Three tiers give nuance: automatic acceptance for high confidence, flagging for review without blocking.

**Alternatives considered**:
- Binary pass/fail: Too coarse; loses partially-good results
- Confidence score only: Requires users to pick thresholds; less actionable

### 6. AI Integration: Optional, Audit Trail, No Authority Over Core Mapping

**Decision**: AI modes (`--ai-mode off/review/normalize`) are CLI flags, not required. AI can suggest corrections but never silently changes aircraft-price mappings. All AI suggestions are logged with `reviewed_by_ai` flag.

**Rationale**: Requirements emphasize deterministic extraction. AI helps edge cases but can't be source of truth for pricing data. Audit trail satisfies compliance needs.

**Alternatives considered**:
- AI-first extraction: Too expensive; unpredictable; requires API dependency
- No AI: Loses value on legitimately ambiguous cases (e.g., OCR errors in numbers)

### 7. Testing Strategy: Ground Truth from Stage 0, Regression Suite Before Production

**Decision**: Stage 0 produces manually-annotated ground truth from 2-3 real PDFs. Every change is regression-tested against this before merging. Benchmark results drive engine selection.

**Rationale**: Without ground truth, no objective quality measure. Real PDFs reveal edge cases synthetic tests miss.

**Alternatives considered**:
- Synthetic test data: Cleaner but doesn't match real document complexity
- Manual testing only: Doesn't scale; introduces drift

## Risks / Trade-offs

**Risk: OCR engines may not handle Cyrillic reliably**  
→ Mitigation: Stage 1 benchmark tests Russian text specifically; fallback to multiple engines

**Risk: Table structure variation exceeds what mapper handles**  
→ Mitigation: Ground truth from stage 0 captures structure patterns; mapper designed for extensibility

**Risk: Dependency on large Python packages (Docling, PaddleOCR) complicates deployment**  
→ Mitigation: Docker containerization planned in stage 7-8; accept larger image size for MVP

**Risk: Processing time for large PDFs may be prohibitive**  
→ Mitigation: Page-level parallelization possible; optimize after MVP if needed

**Risk: Ground truth annotation is manual and time-consuming**  
→ Mitigation: Limited to 4-6 pages in stage 0; quality over quantity for MVP

**Trade-off: Two-level JSON increases output size**  
→ Accept for MVP; raw layer provides debugging value that justifies cost

**Trade-off: Specialized aircraft-price mapper reduces reusability for other document types**  
→ Accept; this tool is domain-specific by design; generic parser wouldn't meet accuracy requirements

## Migration Plan

N/A - Greenfield project with no existing system to migrate from.

## Open Questions

1. **Exact AI API provider for review/normalize modes?** Options: Claude, OpenAI, local LLM. Decision deferred to stage 6 after core extraction works.

2. **PDF sample availability**: Do we have 2-3 real price lists for ground truth? If not, stage 0 blocked.

3. **Dictionary seed data**: Do we have initial aircraft model list (An-24, Yak-40, etc.)? Can start with ~20 common models and expand.

4. **Performance target**: What's acceptable processing time per page? Assume 5-10 seconds for MVP; optimize if user feedback demands faster.

5. **Schema versioning strategy**: How to handle changes to normalized JSON schema post-MVP? Consider semantic versioning in `schema_version` field.
