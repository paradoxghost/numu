from __future__ import annotations

from datetime import datetime

from app.config import settings
from app.schemas.learner import LearnerRecord
from app.services.aggregation import AggregationService
from app.services.cache import TTLCache
from app.services.normalization import NormalizationService
from app.services.provider_client import ProviderClient
from app.services.survey_client import SurveyGateway


class DataService:
    def __init__(self) -> None:
        self.cache = TTLCache(settings.cache_ttl_seconds)
        self.survey = SurveyGateway()
        self.provider = ProviderClient()

    async def load(self, start_date: str | None = None, end_date: str | None = None, force: bool = False) -> AggregationService:
        if not force:
            entry = self.cache.get()
            if entry:
                return entry.value

        survey_payload = await self.survey.fetch_dataset(start_date=start_date, end_date=end_date)
        provider_records = self.provider.load_provider_records()
        normalizer = NormalizationService(provider_records)
        learners: list[LearnerRecord] = [
            normalizer.normalize(r, default_survey_id=survey_payload.get("survey_id"))
            for r in survey_payload.get("responses", [])
            if r.get("submission_status") in ["completed", None]
        ]

        service = AggregationService(
            learners=learners,
            last_response_date=survey_payload.get("last_response_date"),
            cache_loaded_at=datetime.utcnow().isoformat(),
        )
        self.cache.set(service)
        return service
