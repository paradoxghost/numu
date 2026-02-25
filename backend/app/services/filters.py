from __future__ import annotations

from dataclasses import dataclass
from datetime import datetime


@dataclass
class AnalyticsFilters:
    channel: str | None = None
    entity_name: str | None = None
    region: str | None = None
    city: str | None = None
    track: str | None = None
    provider: str | None = None
    date_from: datetime | None = None
    date_to: datetime | None = None


@dataclass
class LearnersListFilters(AnalyticsFilters):
    page: int = 1
    limit: int = 20
    search: str | None = None
