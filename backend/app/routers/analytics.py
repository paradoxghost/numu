from __future__ import annotations

from datetime import datetime
from typing import Optional

from fastapi import APIRouter, HTTPException, Query

from app.schemas.models import (
    DisseminationResponse,
    GeographyResponse,
    InterestsResponse,
    LearnersResponse,
    SummaryResponse,
)
from app.services.learner_service import LearnerService, ListOptions, QueryFilters

router = APIRouter(prefix="/api", tags=["analytics"])
service = LearnerService()


def build_filters(
    channel: Optional[str] = None,
    entity_name: Optional[str] = None,
    region: Optional[str] = None,
    city: Optional[str] = None,
    track: Optional[str] = None,
    provider: Optional[str] = None,
    date_from: Optional[datetime] = None,
    date_to: Optional[datetime] = None,
) -> QueryFilters:
    return QueryFilters(
        channel=channel,
        entity_name=entity_name,
        region=region,
        city=city,
        track=track,
        provider=provider,
        date_from=date_from,
        date_to=date_to,
    )


@router.get("/summary", response_model=SummaryResponse)
def get_summary(
    channel: Optional[str] = None,
    entity_name: Optional[str] = None,
    region: Optional[str] = None,
    city: Optional[str] = None,
    track: Optional[str] = None,
    provider: Optional[str] = None,
    date_from: Optional[datetime] = Query(default=None),
    date_to: Optional[datetime] = Query(default=None),
):
    return service.summary(build_filters(channel, entity_name, region, city, track, provider, date_from, date_to))


@router.get("/dissemination", response_model=DisseminationResponse)
def get_dissemination(
    channel: Optional[str] = None,
    entity_name: Optional[str] = None,
    region: Optional[str] = None,
    city: Optional[str] = None,
    track: Optional[str] = None,
    provider: Optional[str] = None,
    date_from: Optional[datetime] = Query(default=None),
    date_to: Optional[datetime] = Query(default=None),
):
    return service.dissemination(build_filters(channel, entity_name, region, city, track, provider, date_from, date_to))


@router.get("/interests", response_model=InterestsResponse)
def get_interests(
    channel: Optional[str] = None,
    entity_name: Optional[str] = None,
    region: Optional[str] = None,
    city: Optional[str] = None,
    track: Optional[str] = None,
    provider: Optional[str] = None,
    date_from: Optional[datetime] = Query(default=None),
    date_to: Optional[datetime] = Query(default=None),
):
    return service.interests(build_filters(channel, entity_name, region, city, track, provider, date_from, date_to))


@router.get("/geography", response_model=GeographyResponse)
def get_geography(
    channel: Optional[str] = None,
    entity_name: Optional[str] = None,
    region: Optional[str] = None,
    city: Optional[str] = None,
    track: Optional[str] = None,
    provider: Optional[str] = None,
    date_from: Optional[datetime] = Query(default=None),
    date_to: Optional[datetime] = Query(default=None),
):
    return service.geography(build_filters(channel, entity_name, region, city, track, provider, date_from, date_to))


@router.get("/learners", response_model=LearnersResponse)
def get_learners(
    channel: Optional[str] = None,
    entity_name: Optional[str] = None,
    region: Optional[str] = None,
    city: Optional[str] = None,
    track: Optional[str] = None,
    provider: Optional[str] = None,
    date_from: Optional[datetime] = Query(default=None),
    date_to: Optional[datetime] = Query(default=None),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100),
    sort_by: str = Query(default="registration_date"),
    sort_order: str = Query(default="desc"),
    search: Optional[str] = Query(default=None),
):
    filters = build_filters(channel, entity_name, region, city, track, provider, date_from, date_to)
    options = ListOptions(page=page, page_size=page_size, sort_by=sort_by, sort_order=sort_order, search=search)
    return service.learners_list(filters, options)


@router.get("/learner/{learner_id}")
def get_learner(learner_id: str):
    learner = service.learner_detail(learner_id)
    if not learner:
        raise HTTPException(status_code=404, detail="Learner not found")
    return learner
