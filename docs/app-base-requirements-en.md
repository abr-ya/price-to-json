# Airport Price List Parser - Base Requirements

Yes, now we can define the architecture much more precisely.

Main conclusion: **the option without LLM connection not only makes sense — it should be the primary MVP mode**. For price lists, the model should not "guess" prices and aircraft correspondence. The base result should be built by a deterministic OCR pipeline, and AI should only be used as an optional assistant for normalization or checking uncertain lines.

## 1. What Exactly the Application Should Extract

The main entity is not just a price list line, but a combination:

```text
Service + specific aircraft or aircraft group + price + billing unit
```

For example:

```json
{
  "service_name": "Aviation security provision",
  "aircraft": {
    "raw_name": "An-24, An-26",
    "models": ["An-24", "An-26"]
  },
  "price": {
    "amount": 18500,
    "currency": "RUB",
    "vat_included": null
  },
  "billing_unit": "per_flight"
}
```

If the price in a table is at the intersection of a service row and an aircraft column, the system must preserve exactly this relationship.

This is more important than beautiful recognition of all document text.

---

# 2. Proposed MVP Architecture

```text
PDF
 │
 ├── page analysis
 │     ├── electronic text
 │     ├── scan
 │     └── mixed variant
 │
 ├── page preparation
 │     ├── rotation
 │     ├── alignment
 │     ├── cleaning
 │     └── rendering to image
 │
 ├── structure extraction
 │     ├── text blocks
 │     ├── tables
 │     ├── rows
 │     ├── columns
 │     └── merged cells
 │
 ├── table model construction
 │
 ├── identification of:
 │     ├── services
 │     ├── aircraft
 │     ├── prices
 │     ├── currencies
 │     └── billing units
 │
 ├── rule checking
 │
 └── JSON
```

## Recommended MVP Stack

```text
Python 3.12
├── Typer — CLI
├── Docling — primary PDF parser
├── PaddleOCR / PP-StructureV3 — alternative table recognition
├── OCRmyPDF — preparation of complex scans
├── PyMuPDF — working with PDF pages
├── Pydantic — schema and result validation
└── pytest — testing
```

Docling can work with scanned PDFs, recognize document structure and export results to lossless JSON. This makes it a good first candidate for the base engine. ([Docling Project][1])

PP-StructureV3 is specifically oriented towards document structure analysis, reading order recovery and table recognition. It's worth keeping as an alternative engine for pages where Docling incorrectly parsed the table. ([GitHub][2])

OCRmyPDF should only be used to prepare problematic scans: correcting rotation, tilt and image cleaning. It should not be responsible for the final table structure. ([OCRmyPDF][3])

---

# 3. Don't Choose One OCR Upfront

Before developing a full parser, I suggest making a small **OCR benchmark**.

Take:

* 2–3 real PDFs;
* 1–2 complex pages from each;
* preferably pages with different types of tables;
* at least one page with a scan or print.

Run them through:

```text
Variant A: Docling
Variant B: OCRmyPDF → Docling
Variant C: PaddleOCR PP-StructureV3
Variant D: electronic PDF text without OCR
```

After that, compare not just recognized text, but:

```text
1. Are table rows correctly found
2. Are columns correctly found
3. Are prices shifted
4. Do prices match the correct aircraft
5. Are merged cells lost
6. Are digits correctly recognized
```

Based on the test, choose:

```text
primary_extractor
fallback_extractor
```

Preliminarily:

```text
primary_extractor: Docling
fallback_extractor: PaddleOCR
scan_preprocessor: OCRmyPDF
```

But the final choice should be based on your documents.

---

# 4. Two JSON Levels

Two results need to be saved.

## Level 1. Extraction Result

This is intermediate JSON, as close to the document as possible:

```json
{
  "document_id": "price-list-001",
  "pages": [
    {
      "page_number": 3,
      "tables": [
        {
          "table_index": 0,
          "rows": [
            [
              "Service name",
              "An-24",
              "Yak-40",
              "Tu-134"
            ],
            [
              "Gangway provision",
              "4500",
              "5200",
              "6800"
            ]
          ]
        }
      ]
    }
  ]
}
```

This level is needed to:

* re-normalize the document;
* change rules without re-running OCR;
* compare different engines;
* find the cause of errors;
* use original tables later.

## Level 2. Normalized JSON

```json
{
  "schema_version": "0.1.0",
  "document": {
    "id": "price-list-001",
    "filename": "airport-services.pdf",
    "primary_language": "ru",
    "page_count": 12
  },
  "price_list": {
    "airport_name": null,
    "effective_from": null,
    "default_currency": "RUB"
  },
  "items": [
    {
      "id": "item-0001",
      "service": {
        "raw_name": "Passenger gangway provision",
        "normalized_name": null
      },
      "aircraft": {
        "raw_name": "An-24",
        "models": ["An-24"],
        "group_name": null
      },
      "price": {
        "raw_value": "4 500,00",
        "amount": 4500.0,
        "currency": "RUB"
      },
      "billing": {
        "unit": "per_service",
        "raw_unit": null
      },
      "source": {
        "page": 3,
        "table": 0,
        "row": 1,
        "column": 1
      },
      "quality": {
        "status": "accepted",
        "confidence": 0.97,
        "review_reasons": []
      }
    }
  ],
  "warnings": []
}
```

Although you don't need the link to page coordinates, I would still save:

```json
{
  "page": 3,
  "table": 0,
  "row": 1,
  "column": 1
}
```

This costs almost nothing, but greatly simplifies diagnostics. Geometric `bbox` coordinates can be omitted.

---

# 5. How Not to Confuse Aircraft and Price

This is the most critical part of the project.

You can't just recognize a table and pass it to a universal converter. A separate module is needed:

```text
Aircraft–Price Mapper
```

It should first determine the table structure.

## Possible Structures

### Aircraft in Columns

```text
Service              An-24      Yak-40     Tu-134
Gangway              4500       5200       6800
Towing               7000       8000       9500
```

Result is expanded into separate items:

```json
[
  {
    "service": "Gangway",
    "aircraft": "An-24",
    "price": 4500
  },
  {
    "service": "Gangway",
    "aircraft": "Yak-40",
    "price": 5200
  },
  {
    "service": "Gangway",
    "aircraft": "Tu-134",
    "price": 6800
  }
]
```

### Aircraft in Rows

```text
Aircraft Type    Gangway     Towing
An-24            4500        7000
Yak-40           5200        8000
```

Parser must recognize the different orientation.

### Aircraft Grouped Together

```text
An-24, An-26, Yak-40 | 5 200
```

Result:

```json
{
  "aircraft": {
    "raw_name": "An-24, An-26, Yak-40",
    "models": ["An-24", "An-26", "Yak-40"],
    "group_name": null
  },
  "price": {
    "amount": 5200,
    "currency": "RUB"
  }
}
```

### Weight Category Specified

```text
Aircraft up to 20 tons
```

Don't try to invent aircraft models:

```json
{
  "aircraft": {
    "raw_name": "Aircraft up to 20 tons",
    "models": [],
    "group_name": "Aircraft up to 20 tons",
    "constraints": {
      "maximum_takeoff_weight_tons": 20
    }
  }
}
```

---

# 6. Quality Control Without LLM

For your task, you can make sufficiently strong automatic checking with ordinary rules.

## Price Validation

```text
Price must:

- contain numeric value;
- be greater than or equal to zero;
- have acceptable number of decimal places;
- not contain letters inside number;
- correctly handle spaces;
- correctly handle comma as decimal separator;
- correctly recognize OCR errors O/0 and З/3.
```

But OCR errors cannot be automatically corrected without marking.

For example:

```json
{
  "raw_value": "I5 000",
  "amount": 15000,
  "corrections": [
    {
      "from": "I",
      "to": "1",
      "rule": "numeric_context"
    }
  ],
  "quality": {
    "status": "review_required",
    "review_reasons": ["ocr_character_replacement"]
  }
}
```

## Table Row Validation

If five aircraft are found in the header, but only four prices in the service row:

```json
{
  "code": "column_count_mismatch",
  "message": "For 5 aircraft columns found 4 price values",
  "page": 4,
  "table": 1,
  "row": 7
}
```

## Column Correspondence Check

Can compare:

```text
number of headers;
number of cells;
positions of empty cells;
merged cells;
table continuation on next page.
```

## Aircraft Name Validation

Need a local dictionary of spelling variants:

```json
{
  "An-24": [
    "An-24",
    "АН-24",
    "АН 24",
    "Ан 24",
    "AN-24"
  ],
  "Yak-40": [
    "Yak-40",
    "ЯК-40",
    "ЯК 40",
    "YAK-40"
  ]
}
```

But the `raw_name` value should always be preserved.

---

# 7. Quality Statuses

I wouldn't limit to `requires_review: true/false`.

Better to use three statuses:

```text
accepted
review_recommended
review_required
```

Example:

```json
{
  "status": "review_recommended",
  "confidence": 0.78,
  "review_reasons": [
    "low_ocr_confidence",
    "aircraft_name_not_in_dictionary"
  ]
}
```

### `accepted`

* table structure is unambiguous;
* price recognized confidently;
* aircraft identified;
* number of columns matches.

### `review_recommended`

* result is most likely correct;
* there's an unknown aircraft model;
* OCR made an acceptable replacement;
* table header recognized with lower confidence.

### `review_required`

* price is missing;
* two interpretations of number possible;
* number of columns doesn't match;
* unclear which aircraft the price belongs to;
* part of table lost;
* potentially incorrect cell merging detected.

For any status, JSON is formed. This corresponds to your requirement: result always exists, but problematic places are explicitly marked.

---

# 8. AI API Role

In MVP I would make three modes:

```bash
--ai-mode off
--ai-mode review
--ai-mode normalize
```

## `off`

Completely local processing:

```text
PDF → OCR → table → rules → JSON
```

This is the default mode.

## `review`

Model receives only disputed items:

```json
{
  "headers": ["Service", "An-24", "Yak-40"],
  "row": ["Boarding-disembarking", "450О", "5200"],
  "parser_result": {
    "An-24": 4500,
    "Yak-40": 5200
  },
  "problem": "Character О in numeric value"
}
```

Model can suggest correction, but item remains marked as AI-reviewed:

```json
{
  "reviewed_by_ai": true,
  "ai_suggestion": 4500,
  "accepted_automatically": false
}
```

## `normalize`

Model is only used for name normalization:

```text
«Passenger departure service»
→ passenger_departure_handling
```

It doesn't change:

* price;
* currency;
* aircraft;
* row and column correspondence.

## Important Architectural Rule

```text
LLM must not independently assign price to aircraft.
```

It can explain the problem or suggest correction, but the original table relationship must be determined by OCR and programmatic rules.

---

# 9. Project Structure

```text
airport-price-parser/
├── pyproject.toml
├── README.md
├── src/
│   └── airport_price_parser/
│       ├── cli.py
│       ├── config.py
│       │
│       ├── domain/
│       │   ├── document.py
│       │   ├── table.py
│       │   ├── service.py
│       │   ├── aircraft.py
│       │   ├── price.py
│       │   └── quality.py
│       │
│       ├── extractors/
│       │   ├── base.py
│       │   ├── docling.py
│       │   ├── paddleocr.py
│       │   └── native_pdf.py
│       │
│       ├── preprocessing/
│       │   ├── pdf_detector.py
│       │   ├── page_renderer.py
│       │   └── ocrmypdf.py
│       │
│       ├── parsing/
│       │   ├── table_classifier.py
│       │   ├── header_detector.py
│       │   ├── aircraft_parser.py
│       │   ├── price_parser.py
│       │   ├── service_parser.py
│       │   └── aircraft_price_mapper.py
│       │
│       ├── validation/
│       │   ├── table_rules.py
│       │   ├── price_rules.py
│       │   └── quality_score.py
│       │
│       ├── normalization/
│       │   ├── rule_based.py
│       │   └── ai_optional.py
│       │
│       └── output/
│           ├── raw_json.py
│           ├── normalized_json.py
│           └── report.py
│
├── dictionaries/
│   ├── aircraft.json
│   ├── currencies.json
│   └── billing_units.json
│
├── schemas/
│   ├── raw-extraction.schema.json
│   └── airport-price-list.schema.json
│
├── tests/
│   ├── fixtures/
│   ├── unit/
│   ├── integration/
│   └── regression/
│
└── examples/
```

Pydantic is convenient for validating internal models and final JSON: it allows describing data structure with Python types and validating received values. ([Pydantic][4])

---

# 10. First MVP CLI

Example run:

```bash
airport-price-parser extract ./documents/price-list.pdf \
  --pages 3-4 \
  --language ru \
  --extractor docling \
  --ai-mode off \
  --output ./output/price-list
```

Re-run with different engine:

```bash
airport-price-parser extract ./documents/price-list.pdf \
  --pages 3-4 \
  --language ru \
  --extractor paddleocr \
  --ai-mode off \
  --output ./output/price-list-paddle
```

Compare results:

```bash
airport-price-parser compare \
  ./output/price-list \
  ./output/price-list-paddle
```

Full document:

```bash
airport-price-parser extract ./documents/price-list.pdf \
  --language ru \
  --extractor auto \
  --ai-mode off \
  --output ./output/price-list-full
```

---

# 11. Development Stages

## Stage 0. Document Research

* collect 2–3 files;
* select 4–6 characteristic pages;
* mark correct values manually;
* determine table types;
* create minimal aircraft dictionary.

Result:

```text
fixtures/
ground-truth/
document-analysis.md
```

## Stage 1. OCR Benchmark

* Docling;
* Docling after OCRmyPDF;
* PaddleOCR;
* embedded PDF text extraction;
* table comparison;
* choose primary and fallback.

## Stage 2. Basic CLI

* PDF loading;
* page selection;
* page type detection;
* extractor launch;
* raw JSON saving;
* logging.

## Stage 3. Price List Parser

* find tariff tables;
* determine headers;
* extract services;
* extract aircraft;
* extract prices;
* expand tables into flat list.

## Stage 4. Quality Checking

* numeric validation;
* column count checking;
* aircraft model checking;
* review statuses;
* warnings list;
* final confidence score.

## Stage 5. Regression Tests

For each test PDF save reference:

```text
PDF + parameters → expected JSON
```

After code changes check:

```text
are lines missing;
have prices changed;
have aircraft swapped places;
have new warnings appeared.
```

## Stage 6. Optional AI Review

Connect only after `ai-mode=off` mode works stably.

## Stage 7. Web API

```text
Node.js API
    ↓
Python CLI or Python worker
```

## Stage 8. Web Interface

* PDF upload;
* page selection;
* recognition parameters;
* launch;
* status;
* table view;
* filter problematic items;
* re-run;
* download JSON.

---

# 12. Web Architecture

For your volume at start, you don't need Redis, Celery and complex queue.

Sufficient:

```text
Next.js
   ↓
Node.js API
   ↓
launch Python worker
   ↓
file directory results
```

For example:

```text
storage/
├── documents/
│   └── document-001/
│       ├── source.pdf
│       ├── runs/
│       │   ├── run-001/
│       │   │   ├── config.json
│       │   │   ├── raw.json
│       │   │   ├── normalized.json
│       │   │   └── log.txt
│       │   └── run-002/
│       └── current.json
```

Node.js can launch worker:

```bash
python -m airport_price_parser extract \
  --input /storage/documents/doc-001/source.pdf \
  --config /storage/documents/doc-001/runs/run-001/config.json
```

When volume increases, direct launch can be replaced with job queue without changing the OCR module itself.

---

# 13. Deployment

For the final variant, better to use Docker Compose:

```yaml
services:
  web:
    build: ./web
    restart: unless-stopped

  worker:
    build: ./worker
    restart: unless-stopped

  postgres:
    image: postgres
    restart: unless-stopped
```

PM2 is not required in this scheme:

* Node.js works in container;
* Python worker works in container;
* Docker automatically restarts services;
* startup after reboot is ensured by Docker daemon.

For the first CLI version, the application can be run without a server at all.

---

# Final Solution

I recommend fixing the following principles:

```text
1. Python — recognition core.
2. Node.js / Next.js — future web interface.
3. Main mode works without external AI model.
4. Docling — first candidate for main extractor.
5. PaddleOCR — alternative extractor for complex tables.
6. OCRmyPDF — preparation of bad scans.
7. AI doesn't assign prices to aircraft.
8. Each price is stored with specific aircraft.
9. For any uncertainty, JSON is still created.
10. Uncertain records get review status and reasons.
11. All original values are saved alongside normalized ones.
12. Before web interface, CLI and regression test suite are built.
```

Next practical step is to create detailed project backlog: from repository structure and OCR benchmark to CLI MVP, tests and subsequent web version.

[1]: https://docling-project.github.io/docling/usage/supported_formats/?utm_source=chatgpt.com "Supported formats - Docling"
[2]: https://github.com/PADDLEPADDLE/PADDLEOCR?utm_source=chatgpt.com "PaddlePaddle/PaddleOCR: Turn any PDF or image ..."
[3]: https://ocrmypdf.readthedocs.io/en/latest/cookbook.html?utm_source=chatgpt.com "Cookbook — ocrmypdf 17.8.0 documentation - Read the Docs"
[4]: https://pydantic.dev/docs/validation/latest/get-started/?utm_source=chatgpt.com "Welcome to Pydantic | Pydantic Docs"
