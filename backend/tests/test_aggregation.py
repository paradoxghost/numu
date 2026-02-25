from datetime import datetime

from app.schemas.learner import LearnerRecord
from app.services.aggregation import AggregationService
from app.services.filters import AnalyticsFilters, LearnersListFilters


def _learner(i: int, channel: str, region: str, track: str) -> LearnerRecord:
    return LearnerRecord(
        learner_id=f"l{i}",
        source_response_id=f"r{i}",
        survey_id="s",
        respondent_name=f"Learner {i}",
        respondent_email=f"l{i}@e.com",
        respondent_phone="",
        age_range="25-34",
        employment_status="Employed",
        job_level="Entry",
        industry="IT",
        years_of_experience="2-4",
        channel=channel,
        entity_name="USJ",
        selected_training_track=track,
        motivations=["Career"],
        preferred_learning_format="Online",
        self_assessed_skill_level="Beginner",
        reported_challenges=["Time Constraints"],
        geo_country="Lebanon",
        geo_region=region,
        geo_city="City",
        normalized_region=region,
        normalized_city="City",
        submission_status="completed",
        created_at=datetime(2026, 1, 1),
        updated_at=datetime(2026, 1, 1),
    )


def test_dissemination_and_geography_shapes() -> None:
    svc = AggregationService([
        _learner(1, "Universities", "Beirut", "GenAI"),
        _learner(2, "NGOs", "North", "AI Fundamentals"),
    ], "2026-01-02T00:00:00Z", "2026-01-02T00:00:00Z")
    d, _ = svc.dissemination(AnalyticsFilters())
    g, _ = svc.geography(AnalyticsFilters())
    assert "registrations_by_channel" in d
    assert "underrepresented_regions" in g


def test_learners_filter_and_pagination() -> None:
    svc = AggregationService([
        _learner(1, "Universities", "Beirut", "GenAI"),
        _learner(2, "NGOs", "North", "AI Fundamentals"),
    ], None, None)
    data, _ = svc.learners(LearnersListFilters(region="Beirut", page=1, limit=10, search="Learner 1"))
    assert data["pagination"]["total"] == 1
