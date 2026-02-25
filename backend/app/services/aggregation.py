from __future__ import annotations

from collections import Counter
from datetime import datetime
from math import ceil

from app.schemas.learner import LearnerRecord
from app.services.filters import AnalyticsFilters, LearnersListFilters


class AggregationService:
    def __init__(self, learners: list[LearnerRecord], last_response_date: str | None, cache_loaded_at: str | None) -> None:
        self.learners = learners
        self.last_response_date = last_response_date
        self.cache_loaded_at = cache_loaded_at

    def _filtered(self, f: AnalyticsFilters) -> list[LearnerRecord]:
        items = self.learners
        if f.channel:
            items = [x for x in items if x.channel.lower() == f.channel.lower()]
        if f.entity_name:
            items = [x for x in items if x.entity_name.lower() == f.entity_name.lower()]
        if f.region:
            items = [x for x in items if x.normalized_region.lower() == f.region.lower()]
        if f.city:
            items = [x for x in items if x.normalized_city.lower() == f.city.lower()]
        if f.track:
            items = [x for x in items if x.selected_training_track.lower() == f.track.lower()]
        if f.provider:
            items = [x for x in items if any(p.provider_name.lower() == f.provider.lower() for p in x.provider_status)]
        if f.date_from:
            items = [x for x in items if x.created_at >= f.date_from]
        if f.date_to:
            items = [x for x in items if x.created_at <= f.date_to]
        return items

    def _meta(self, total_records: int) -> dict:
        return {
            "total_records": total_records,
            "last_updated": self.last_response_date,
            "cache_loaded_at": self.cache_loaded_at,
        }

    def summary(self, f: AnalyticsFilters) -> tuple[dict, dict]:
        items = self._filtered(f)
        providers = Counter()
        for x in items:
            for p in x.provider_status:
                if p.completion_status.lower() == "completed":
                    providers[p.provider_name] += 1

        top_channel = Counter([x.channel for x in items]).most_common(1)
        top_track = Counter([x.selected_training_track for x in items]).most_common(1)
        data = {
            "total_learners": len(items),
            "total_completed_submissions": len([x for x in items if x.submission_status == "completed"]),
            "active_regions_count": len(set(x.normalized_region for x in items)),
            "active_entities_count": len(set(x.entity_name for x in items)),
            "top_channel": top_channel[0][0] if top_channel else None,
            "top_track": top_track[0][0] if top_track else None,
            "last_response_date": self.last_response_date,
            "provider_completion_summary": [{"provider_name": k, "completed": v} for k, v in providers.items()],
        }
        return data, self._meta(len(items))

    def dissemination(self, f: AnalyticsFilters) -> tuple[dict, dict]:
        items = self._filtered(f)
        by_channel = Counter([x.channel for x in items])
        subentity = Counter([(x.channel, x.entity_name) for x in items])
        over_time = Counter([x.created_at.date().isoformat() for x in items])
        uptake = Counter([(x.channel, x.selected_training_track) for x in items])
        top_entities = sorted(
            [{"entity_name": e, "channel": c, "count": n} for (c, e), n in subentity.items()],
            key=lambda x: x["count"],
            reverse=True,
        )[:10]
        conversion_proxy = []
        for channel in by_channel:
            channel_items = [x for x in items if x.channel == channel]
            completed = sum(
                1
                for x in channel_items
                if any(p.completion_status.lower() == "completed" for p in x.provider_status)
            )
            conversion_proxy.append(
                {
                    "channel": channel,
                    "learners": len(channel_items),
                    "completed_any_provider": completed,
                    "completion_rate": round((completed / len(channel_items) * 100), 2) if channel_items else 0,
                }
            )

        data = {
            "registrations_by_channel": [{"channel": k, "count": v} for k, v in by_channel.items()],
            "subentity_breakdown": [{"channel": c, "entity_name": e, "count": n} for (c, e), n in subentity.items()],
            "registrations_over_time": [{"date": d, "count": c} for d, c in sorted(over_time.items())],
            "track_uptake_by_channel": [{"channel": c, "track": t, "count": n} for (c, t), n in uptake.items()],
            "top_entities": top_entities,
            "conversion_proxy": conversion_proxy,
        }
        return data, self._meta(len(items))

    def interests(self, f: AnalyticsFilters) -> tuple[dict, dict]:
        items = self._filtered(f)
        data = {
            "track_demand": [{"track": k, "count": v} for k, v in Counter(x.selected_training_track for x in items).items()],
            "motivations_distribution": [{"motivation": k, "count": v} for k, v in Counter(m for x in items for m in x.motivations).items()],
            "challenges_distribution": [{"challenge": k, "count": v} for k, v in Counter(c for x in items for c in x.reported_challenges).items()],
            "preferred_learning_format_distribution": [
                {"format": k, "count": v} for k, v in Counter(x.preferred_learning_format for x in items).items()
            ],
            "skill_level_distribution": [
                {"skill_level": k, "count": v} for k, v in Counter(x.self_assessed_skill_level for x in items).items()
            ],
        }
        return data, self._meta(len(items))

    def geography(self, f: AnalyticsFilters) -> tuple[dict, dict]:
        items = self._filtered(f)
        reg = Counter(x.normalized_region for x in items)
        city = Counter((x.normalized_city, x.normalized_region) for x in items)
        avg = (sum(reg.values()) / len(reg)) if reg else 0
        data = {
            "regional_distribution": [{"region": r, "count": c} for r, c in reg.items()],
            "city_distribution": [{"city": ct, "region": rg, "count": c} for (ct, rg), c in city.items()],
            "underrepresented_regions": sorted(
                [{"region": r, "count": c, "gap_score": round(max(0, avg - c), 2)} for r, c in reg.items() if c < avg],
                key=lambda x: x["gap_score"],
                reverse=True,
            ),
            "channel_effectiveness_by_region": [
                {"region": r, "channel": ch, "count": c}
                for (r, ch), c in Counter((x.normalized_region, x.channel) for x in items).items()
            ],
        }
        return data, self._meta(len(items))

    def learners(self, f: LearnersListFilters) -> tuple[dict, dict]:
        items = self._filtered(f)
        if f.search:
            q = f.search.lower().strip()
            items = [x for x in items if q in x.respondent_name.lower() or q in (x.respondent_email or "").lower()]

        total = len(items)
        limit = max(1, min(f.limit, 100))
        page = max(1, f.page)
        total_pages = max(1, ceil(total / limit)) if total else 1
        start = (page - 1) * limit
        rows = items[start : start + limit]

        data = {
            "items": [
                {
                    "learner_id": x.learner_id,
                    "name": x.respondent_name,
                    "email": x.respondent_email,
                    "region": x.normalized_region,
                    "channel": x.channel,
                    "entity_name": x.entity_name,
                    "track": x.selected_training_track,
                    "provider_status": [p.model_dump() for p in x.provider_status],
                }
                for x in rows
            ],
            "pagination": {"page": page, "limit": limit, "total": total, "total_pages": total_pages},
        }
        return data, self._meta(total)

    def learner_detail(self, learner_id: str) -> dict | None:
        learner = next((x for x in self.learners if x.learner_id == learner_id), None)
        if not learner:
            return None
        return {
            "learner_id": learner.learner_id,
            "admin": {
                "name": learner.respondent_name,
                "email": learner.respondent_email,
                "phone": learner.respondent_phone,
            },
            "demographics": {
                "age_range": learner.age_range,
                "employment_status": learner.employment_status,
                "job_level": learner.job_level,
                "industry": learner.industry,
                "years_of_experience": learner.years_of_experience,
            },
            "program": {
                "selected_training_track": learner.selected_training_track,
                "channel": learner.channel,
                "entity_name": learner.entity_name,
                "preferred_learning_format": learner.preferred_learning_format,
                "self_assessed_skill_level": learner.self_assessed_skill_level,
                "motivations": learner.motivations,
                "reported_challenges": learner.reported_challenges,
            },
            "location": {
                "country": learner.geo_country,
                "region": learner.normalized_region,
                "city": learner.normalized_city,
            },
            "provider_status": [p.model_dump() for p in learner.provider_status],
            "meta": {
                "created_at": learner.created_at.isoformat(),
                "updated_at": learner.updated_at.isoformat(),
                "source_response_id": learner.source_response_id,
            },
        }
