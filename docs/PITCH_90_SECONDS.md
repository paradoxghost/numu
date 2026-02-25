# 90-second pitch

## Problem
NUMŪ decision-makers need more than signup counts. They must know which channels drive adoption, which regions are underrepresented, and what barriers learners report.

## Solution
We built a survey-first national monitoring dashboard that turns raw registration responses into policy-ready insights.

## Architecture
The backend is responsible for data quality and analytics: ingest, normalize, enrich, aggregate, and expose APIs. The frontend is lightweight and reads processed data only.

## Demo walkthrough
We start with KPIs and last update time, then show dissemination channel performance and sub-entity drilldown, highlight underrepresented regions, and open learner-level profiles with provider progress badges.

## Why this is strong
This design is practical for public programs: robust to messy forms, resilient with mock fallback, and directly actionable for strategy and outreach planning.
