from __future__ import annotations

from datetime import datetime
from typing import List, Literal, Optional

from pydantic import BaseModel, Field


class ProviderProgress(BaseModel):
    provider_name: str
    progress_percent: float
    completion_status: str
    certificate_status: Optional[str] = None


class Learner(BaseModel):
    learner_id: str
    name: str
    email: Optional[str] = None
    phone: Optional[str] = None
    age_range: str
    employment_status: str
    job_level: str
    industry: str
    years_of_experience: str
    channel: str
    entity_name: str
    selected_training_track: str
    motivations: List[str]
    challenges: List[str]
    preferred_learning_format: str
    self_assessed_skill_level: str
    region: str
    city: str
    registration_date: datetime
    provider_progress: List[ProviderProgress] = Field(default_factory=list)


class FilterParams(BaseModel):
    channel: Optional[str] = None
    entity_name: Optional[str] = None
    region: Optional[str] = None
    city: Optional[str] = None
    track: Optional[str] = None
    provider: Optional[str] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None


class LearnerListParams(BaseModel):
    page: int = 1
    page_size: int = 20
    sort_by: Literal["name", "registration_date", "region", "channel", "track"] = "registration_date"
    sort_order: Literal["asc", "desc"] = "desc"
    search: Optional[str] = None


class SummaryResponse(BaseModel):
    filters_applied: dict
    total_registrations: int
    unique_entities: int
    tracks_covered: int
    regions_covered: int
    provider_enrichment: List[dict]


class DisseminationResponse(BaseModel):
    filters_applied: dict
    registrations_by_channel: List[dict]
    subentity_breakdown: List[dict]
    registrations_over_time: List[dict]
    track_uptake_by_channel: List[dict]


class InterestsResponse(BaseModel):
    filters_applied: dict
    track_demand: List[dict]
    motivations_distribution: List[dict]
    challenges_distribution: List[dict]


class GeographyResponse(BaseModel):
    filters_applied: dict
    regional_distribution: List[dict]
    underrepresented_regions: List[dict]
    channel_effectiveness_by_region: List[dict]


class LearnersResponse(BaseModel):
    filters_applied: dict
    total: int
    page: int
    page_size: int
    total_pages: int
    items: List[dict]
