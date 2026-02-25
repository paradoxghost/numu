from __future__ import annotations

from datetime import datetime
from typing import Any

from pydantic import BaseModel, Field


class ProviderStatus(BaseModel):
    provider_name: str
    progress_percent: float
    completion_status: str
    certificate_status: str | None = None
    last_activity_at: str | None = None


class LearnerRecord(BaseModel):
    learner_id: str
    source_response_id: str
    survey_id: str
    respondent_name: str
    respondent_email: str | None = None
    respondent_phone: str | None = None

    age_range: str
    employment_status: str
    job_level: str
    industry: str
    years_of_experience: str

    channel: str
    entity_name: str
    utm_source: str | None = None
    utm_medium: str | None = None
    utm_campaign: str | None = None

    selected_training_track: str
    motivations: list[str] = Field(default_factory=list)
    preferred_learning_format: str
    self_assessed_skill_level: str
    reported_challenges: list[str] = Field(default_factory=list)

    geo_country: str
    geo_region: str
    geo_city: str
    normalized_region: str
    normalized_city: str

    submission_status: str
    created_at: datetime
    updated_at: datetime

    raw_answers: dict[str, Any] = Field(default_factory=dict)
    provider_status: list[ProviderStatus] = Field(default_factory=list)
