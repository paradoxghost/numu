from datetime import datetime

from fastapi import APIRouter, HTTPException

from app.schemas.api import ApiResponse
from app.services.data_service import DataService
from app.services.filters import LearnersListFilters

router = APIRouter(prefix="/api", tags=["learners"])
service = DataService()


@router.get("/learners", response_model=ApiResponse)
async def get_learners(
    channel: str | None = None,
    entity_name: str | None = None,
    region: str | None = None,
    city: str | None = None,
    track: str | None = None,
    provider: str | None = None,
    date_from: datetime | None = None,
    date_to: datetime | None = None,
    page: int = 1,
    limit: int = 20,
    search: str | None = None,
):
    agg = await service.load()
    f = LearnersListFilters(channel, entity_name, region, city, track, provider, date_from, date_to, page, limit, search)
    data, meta = agg.learners(f)
    return ApiResponse(data=data, filters_applied=f.__dict__, meta=meta)


@router.get("/learner/{learner_id}", response_model=ApiResponse)
async def get_learner(learner_id: str):
    agg = await service.load()
    data = agg.learner_detail(learner_id)
    if not data:
        raise HTTPException(status_code=404, detail="Learner not found")
    return ApiResponse(data=data, meta={"last_updated": agg.last_response_date, "total_records": len(agg.learners)})


@router.post("/refresh", response_model=ApiResponse)
async def refresh():
    agg = await service.load(force=True)
    return ApiResponse(data={"refreshed": True}, meta={"last_updated": agg.last_response_date, "total_records": len(agg.learners)})
