# NUMŪ Architecture (Two-Tier + Survey-First)

## Two-tier architecture
1. **Backend (FastAPI)**: fetches survey responses, normalizes dynamic answers into a stable learner model, enriches with provider progress, computes analytics, and exposes API endpoints.
2. **Frontend (React dashboard)**: consumes backend-processed payloads and renders policy-focused visual insights and learner details.

## Survey-first model
- **Primary truth**: survey responses from NUMŪ registration.
- **Secondary enrichment**: Microsoft/Oracle progress records merged by learner_id.

## End-to-end flow
1. Survey client calls `/api/surveys`, `/api/surveys/slug/{slug}`, `/api/responses` with pagination, and `/api/responses/last-response-date`.
2. Normalizer maps dynamic `responses` keys via alias map (age/channel/track/challenges etc.), infers channel from UTM when needed, and stores unmapped fields in `raw_answers`.
3. Provider service loads local provider status and enriches learner records.
4. Aggregation service computes dissemination/interests/geography/summary and learner list/detail datasets.
5. Routers return consistent response envelopes:
   `{ success, data, filters_applied, meta }`.

## Reliability for demo
- `USE_MOCK_DATA=true` serves realistic local payloads.
- Automatic fallback to local mock payload if external survey API fails.
- In-memory TTL cache avoids repeated full fetch on every request.
