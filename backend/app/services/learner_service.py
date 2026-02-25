from __future__ import annotations

from collections import Counter, defaultdict
from dataclasses import dataclass
from datetime import datetime, timedelta
from math import ceil
from typing import Dict, List, Optional

from app.clients.survey_client import SurveyClient
from app.schemas.models import Learner
from app.utils.config import settings
from app.utils.normalizers import normalize_learner


@dataclass
class QueryFilters:
    channel: Optional[str] = None
    entity_name: Optional[str] = None
    region: Optional[str] = None
    city: Optional[str] = None
    track: Optional[str] = None
    provider: Optional[str] = None
    date_from: Optional[datetime] = None
    date_to: Optional[datetime] = None


@dataclass
class ListOptions:
    page: int = 1
    page_size: int = 20
    sort_by: str = "registration_date"
    sort_order: str = "desc"
    search: Optional[str] = None


class LearnerService:
    def __init__(self) -> None:
        self.client = SurveyClient()
        self.learners: List[Learner] = []
        self.last_loaded_at: Optional[datetime] = None

    async def load(self, force: bool = False) -> List[Learner]:
        now = datetime.utcnow()
        is_fresh = (
            self.learners
            and self.last_loaded_at
            and now - self.last_loaded_at < timedelta(seconds=settings.cache_ttl_seconds)
        )
        if is_fresh and not force:
            return self.learners

        dataset = await self.client.fetch_dataset()
        provider_map: Dict[str, List[dict]] = defaultdict(list)
        for row in dataset["provider"]:
            provider_map[row.get("learner_id", "")].append(row)

        self.learners = [normalize_learner(item, provider_map) for item in dataset["survey"]]
        self.last_loaded_at = now
        return self.learners

    def apply_filters(self, f: QueryFilters) -> List[Learner]:
        items = self.learners
        if f.channel:
            items = [x for x in items if x.channel.lower() == f.channel.lower()]
        if f.entity_name:
            items = [x for x in items if x.entity_name.lower() == f.entity_name.lower()]
        if f.region:
            items = [x for x in items if x.region.lower() == f.region.lower()]
        if f.city:
            items = [x for x in items if x.city.lower() == f.city.lower()]
        if f.track:
            items = [x for x in items if x.selected_training_track.lower() == f.track.lower()]
        if f.provider:
            items = [x for x in items if any(p.provider_name.lower() == f.provider.lower() for p in x.provider_progress)]
        if f.date_from:
            items = [x for x in items if x.registration_date >= f.date_from]
        if f.date_to:
            items = [x for x in items if x.registration_date <= f.date_to]
        return items

    def summary(self, f: QueryFilters) -> dict:
        filtered = self.apply_filters(f)
        provider_counts = Counter()
        for learner in filtered:
            for p in learner.provider_progress:
                provider_counts[p.provider_name] += 1
        return {
            "filters_applied": f.__dict__,
            "total_registrations": len(filtered),
            "unique_entities": len(set(x.entity_name for x in filtered)),
            "tracks_covered": len(set(x.selected_training_track for x in filtered)),
            "regions_covered": len(set(x.region for x in filtered)),
            "provider_enrichment": [{"provider": k, "count": v} for k, v in provider_counts.items()],
        }

    def dissemination(self, f: QueryFilters) -> dict:
        filtered = self.apply_filters(f)
        by_channel = Counter(x.channel for x in filtered)
        subentity = Counter((x.channel, x.entity_name) for x in filtered)
        over_time = Counter(x.registration_date.date().isoformat() for x in filtered)
        track_channel = Counter((x.channel, x.selected_training_track) for x in filtered)

        return {
            "filters_applied": f.__dict__,
            "registrations_by_channel": [{"channel": k, "count": v} for k, v in by_channel.items()],
            "subentity_breakdown": [
                {"channel": c, "entity_name": e, "count": cnt} for (c, e), cnt in subentity.items()
            ],
            "registrations_over_time": [{"date": d, "count": c} for d, c in sorted(over_time.items())],
            "track_uptake_by_channel": [
                {"channel": c, "track": t, "count": cnt} for (c, t), cnt in track_channel.items()
            ],
        }

    def interests(self, f: QueryFilters) -> dict:
        filtered = self.apply_filters(f)
        track = Counter(x.selected_training_track for x in filtered)
        motivations = Counter(m for x in filtered for m in x.motivations)
        challenges = Counter(c for x in filtered for c in x.challenges)
        return {
            "filters_applied": f.__dict__,
            "track_demand": [{"track": k, "count": v} for k, v in track.items()],
            "motivations_distribution": [{"motivation": k, "count": v} for k, v in motivations.items()],
            "challenges_distribution": [{"challenge": k, "count": v} for k, v in challenges.items()],
        }

    def geography(self, f: QueryFilters) -> dict:
        filtered = self.apply_filters(f)
        region_counts = Counter(x.region for x in filtered)
        avg = (sum(region_counts.values()) / len(region_counts)) if region_counts else 0
        underrepresented = [
            {"region": r, "count": c, "gap_score": round(max(0, avg - c), 2)}
            for r, c in region_counts.items()
            if c < avg
        ]
        by_region_channel = Counter((x.region, x.channel) for x in filtered)
        return {
            "filters_applied": f.__dict__,
            "regional_distribution": [{"region": k, "count": v} for k, v in region_counts.items()],
            "underrepresented_regions": sorted(underrepresented, key=lambda x: x["gap_score"], reverse=True),
            "channel_effectiveness_by_region": [
                {"region": r, "channel": c, "count": n} for (r, c), n in by_region_channel.items()
            ],
        }

    def learners_list(self, f: QueryFilters, options: ListOptions) -> dict:
        filtered = self.apply_filters(f)

        if options.search:
            q = options.search.lower().strip()
            filtered = [
                x for x in filtered if q in x.name.lower() or q in x.email.lower() or q in x.entity_name.lower() or q in x.city.lower()
            ]

        sort_map = {
            "name": lambda x: x.name,
            "registration_date": lambda x: x.registration_date,
            "region": lambda x: x.region,
            "channel": lambda x: x.channel,
            "track": lambda x: x.selected_training_track,
        }
        sorter = sort_map.get(options.sort_by, sort_map["registration_date"])
        filtered = sorted(filtered, key=sorter, reverse=options.sort_order == "desc")

        total = len(filtered)
        page_size = max(1, min(options.page_size, 100))
        page = max(1, options.page)
        total_pages = max(1, ceil(total / page_size)) if total else 1
        start = (page - 1) * page_size
        end = start + page_size
        items = filtered[start:end]

        return {
            "filters_applied": f.__dict__,
            "total": total,
            "page": page,
            "page_size": page_size,
            "total_pages": total_pages,
            "items": [
                {
                    "learner_id": x.learner_id,
                    "name": x.name,
                    "region": x.region,
                    "city": x.city,
                    "channel": x.channel,
                    "entity_name": x.entity_name,
                    "track": x.selected_training_track,
                    "provider_names": [p.provider_name for p in x.provider_progress],
                    "registration_date": x.registration_date.isoformat(),
                }
                for x in items
            ],
        }

    def learner_detail(self, learner_id: str) -> dict | None:
        for x in self.learners:
            if x.learner_id == learner_id:
                return x.model_dump(mode="json")
        return None
