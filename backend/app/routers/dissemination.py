from datetime import datetime

from fastapi import APIRouter

from app.schemas.api import ApiResponse
from app.services.data_service import DataService
from app.services.filters import AnalyticsFilters

router = APIRouter(prefix="/api", tags=["dissemination"])
service = DataService()


@router.get("/dissemination", response_model=ApiResponse)
async def get_dissemination(
    channel: str | None = None,
    entity_name: str | None = None,
    region: str | None = None,
    city: str | None = None,
    track: str | None = None,
    provider: str | None = None,
    date_from: datetime | None = None,
    date_to: datetime | None = None,
):
    agg = await service.load()
    f = AnalyticsFilters(channel, entity_name, region, city, track, provider, date_from, date_to)
    data, meta = agg.dissemination(f)
    return ApiResponse(data=data, filters_applied=f.__dict__, meta=meta)
