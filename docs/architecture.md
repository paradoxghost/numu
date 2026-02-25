# NUMŪ Dashboard Architecture (Survey-First, Two-Tier)

## Why this architecture
- **Tier 1 (Backend Analytics API):** fetches survey records, normalizes categories, merges provider progress, computes policy-oriented aggregates.
- **Tier 2 (Frontend Admin Dashboard):** consumes already-processed API responses and visualizes operational/policy insights.

## Survey-first model
1. **Primary truth:** Registration survey defines learner identity, demographics, location, channel attribution, motivation/challenges, and track preference.
2. **Secondary enrichment:** Microsoft/Oracle records are joined by `learner_id` to add progress/completion context only.

## Data flow
1. Connector reads Survey API with API key and timeout.
2. On failure (or `USE_MOCK_DATA=true`), system serves realistic local mock dataset.
3. Normalizer maps aliases to canonical labels and creates stable `learner_id` if missing.
4. Aggregation engine produces dissemination, interests, geography, summary, and learner list/detail payloads.
5. Frontend applies global filters and renders sections + drilldown.

## Scalability and implementation readiness
- Backend services isolate ingestion/normalization/aggregation for extension.
- Filterable endpoints allow future BI tools/mobile surfaces.
- Mock fallback ensures deterministic hackathon demo reliability.
