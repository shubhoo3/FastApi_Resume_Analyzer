# Resume Analyzer

Full-stack app: React (Vite) + FastApi + SQLite + Google Gemini.

## Prerequisites

- FastApi
- Google Gemini API key

## Setup

Configure backend env:

- Create `server/.env` with:

```
PORT=4000
DATA_DIR=./data
GEMINI_API_KEY=YOUR_KEY
GEMINI_MODEL=gemini-1.5-flash
```


## API

- POST `/api/analyze` form-data `file` (PDF)
- GET `/api/analyses` list
- GET `/api/analyses/:id` detail

## Notes

- PDF text extraction uses `pdf-parse`.
- LLM parsing uses Gemini; output is coerced to JSON.
- Data is saved into `analyses` table in `data/resume_analyzer.sqlite`.
