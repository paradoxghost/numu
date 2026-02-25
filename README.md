# NUMŪ National Program Monitoring & Analytics Dashboard

Policy-focused hackathon prototype for Code4Lebanon x USJ.

## Stack
- Backend: FastAPI
- Frontend: React + Vite + Recharts

## Two-tier + survey-first
- Backend handles ingestion, normalization, enrichment, aggregation, and APIs.
- Frontend consumes processed analytics payloads only.
- Survey responses are source-of-truth; provider progress is enrichment.

## Quick start

### Backend
```bash
cd backend
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
uvicorn app.main:app --reload --port 8000
```

### Frontend
```bash
cd frontend
npm install
npm run dev
```

## Required environment variables
- `SURVEY_API_BASE_URL`
- `SURVEY_API_KEY`
- `SURVEY_SLUG` or `SURVEY_ID`
- `USE_MOCK_DATA=true|false`
- `REQUEST_TIMEOUT_SECONDS`
- `REQUEST_RETRIES`
- `CACHE_TTL_SECONDS`
- `VITE_API_BASE_URL`

## API endpoints
- `GET /api/health`
- `GET /api/summary`
- `GET /api/dissemination`
- `GET /api/interests`
- `GET /api/geography`
- `GET /api/learners`
- `GET /api/learner/{id}`
- `POST /api/refresh` (manual cache refresh)

All analytics endpoints support optional filters:
`channel`, `entity_name`, `region`, `city`, `track`, `provider`, `date_from`, `date_to`.

`/api/learners` supports `page`, `limit`, `search`.

## Testing
```bash
cd backend
pytest
```

## Demo notes
- Use `USE_MOCK_DATA=true` for deterministic hackathon demos.
- If live survey API fails/auth errors occur, backend automatically falls back to local mock payload.

## Docs
- `docs/ARCHITECTURE.md`
- `docs/PITCH_90_SECONDS.md`
- `docs/DEMO_SCRIPT.md`
- `docs/CHECKLIST.md`
