# WorkbookPDF Python Service

**Purpose:** Personalized workbook outlines, exercise planning, and printable PDF generation.

A dedicated FastAPI service for structured workbook outlines and printable worksheet pdfs.

## Requirements

- Python 3.11+

## Run locally

```bash
python -m venv .venv
# Windows: .venv\Scripts\activate
# macOS/Linux: source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload --port 8000
```

## API

- `GET /health`
- `GET /api/v1/capabilities`
- `POST /api/v1/tools/execute` with `{"tool":"workbook_outline","input":{...}}`
- `POST /api/v1/analytics/{action}` with `{"data":{...}}`
- OpenAPI docs: `/docs`

Run tests:

```bash
pytest -q
```

This service is called by the NestJS API for the product's business calculator. Keep it on a private network; do not expose it publicly without authentication, rate limiting, and request logging.

Workbook PDF endpoint: `POST /api/v1/documents/workbook-pdf` returns a base64-encoded worksheet PDF. Question content must be reviewed before distribution.
