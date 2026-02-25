from __future__ import annotations

import logging
from typing import Dict, List

import httpx

from app.data.mock_data import generate_mock_dataset
from app.utils.config import settings

logger = logging.getLogger(__name__)


class SurveyClient:
    async def fetch_dataset(self) -> Dict[str, List[dict]]:
        if settings.use_mock_data:
            logger.info("USE_MOCK_DATA=true, serving local mock dataset")
            return generate_mock_dataset()

        headers = {"x-api-key": settings.survey_api_key} if settings.survey_api_key else {}
        timeout = httpx.Timeout(settings.request_timeout_seconds)

        async with httpx.AsyncClient(timeout=timeout) as client:
            try:
                survey_resp = await client.get(f"{settings.survey_api_base_url}/api/registrations", headers=headers)
                survey_resp.raise_for_status()
                provider_resp = await client.get(f"{settings.survey_api_base_url}/api/provider-progress", headers=headers)
                provider_resp.raise_for_status()
                survey_rows = survey_resp.json()
                provider_rows = provider_resp.json()
                logger.info(
                    "Fetched external datasets successfully",
                    extra={"survey_count": len(survey_rows), "provider_count": len(provider_rows)},
                )
                return {"survey": survey_rows, "provider": provider_rows}
            except httpx.TimeoutException:
                logger.warning("Survey API timeout; falling back to mock dataset")
                return generate_mock_dataset()
            except httpx.HTTPStatusError as exc:
                logger.warning("Survey API status error (%s); falling back to mock dataset", exc.response.status_code)
                return generate_mock_dataset()
            except httpx.RequestError as exc:
                logger.warning("Survey API request error (%s); falling back to mock dataset", str(exc))
                return generate_mock_dataset()
