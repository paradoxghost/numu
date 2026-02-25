from __future__ import annotations

import logging
from typing import Any

import httpx

from app.config import settings
from app.data.mock_data import generate_mock_survey_api_payload

logger = logging.getLogger(__name__)


class SurveyApiClient:
    def __init__(self) -> None:
        self.base_url = settings.survey_api_base_url.rstrip("/")
        self.headers = {"x-api-key": settings.survey_api_key} if settings.survey_api_key else {}
        self.timeout = httpx.Timeout(settings.request_timeout_seconds)

    async def _get(self, path: str, params: dict[str, Any] | None = None) -> dict[str, Any]:
        url = f"{self.base_url}{path}"
        last_exc: Exception | None = None
        for _ in range(settings.request_retries + 1):
            try:
                async with httpx.AsyncClient(timeout=self.timeout) as client:
                    resp = await client.get(url, headers=self.headers, params=params)
                    resp.raise_for_status()
                    return resp.json()
            except Exception as exc:  # narrowed by outer callers
                last_exc = exc
        assert last_exc
        raise last_exc

    async def list_surveys(self, is_active: bool = True, page: int = 1, limit: int = 30) -> dict[str, Any]:
        return await self._get("/api/surveys", {"is_active": is_active, "page": page, "limit": min(limit, 100)})

    async def get_survey_by_slug(self, slug: str) -> dict[str, Any]:
        return await self._get(f"/api/surveys/slug/{slug}")

    async def get_last_response_date(self) -> str | None:
        wrapper = await self._get("/api/responses/last-response-date")
        data = wrapper.get("data") or {}
        return data.get("last_response_date") or data.get("lastResponseDate")

    async def fetch_all_responses(
        self,
        survey_id: str | None,
        submission_status: str = "completed",
        start_date: str | None = None,
        end_date: str | None = None,
    ) -> list[dict[str, Any]]:
        page = 1
        out: list[dict[str, Any]] = []

        while True:
            params = {
                "survey_id": survey_id,
                "submission_status": submission_status,
                "start_date": start_date,
                "end_date": end_date,
                "page": page,
                "limit": 100,
            }
            wrapper = await self._get("/api/responses", params)
            data = wrapper.get("data") or {}
            responses = data.get("responses") or []
            pagination = data.get("pagination") or {}
            out.extend(responses)
            if not pagination.get("hasNextPage"):
                break
            page += 1

        return out


class SurveyGateway:
    def __init__(self) -> None:
        self.client = SurveyApiClient()

    async def fetch_dataset(self, start_date: str | None = None, end_date: str | None = None) -> dict[str, Any]:
        if settings.use_mock_data:
            logger.info("USE_MOCK_DATA enabled, serving local survey payload")
            return generate_mock_survey_api_payload()

        try:
            survey_id = settings.survey_id
            if not survey_id and settings.survey_slug:
                by_slug = await self.client.get_survey_by_slug(settings.survey_slug)
                survey_id = (by_slug.get("data") or {}).get("id")
            if not survey_id:
                surveys = await self.client.list_surveys(is_active=True)
                survey_list = (surveys.get("data") or {}).get("surveys") or []
                survey_id = survey_list[0]["id"] if survey_list else None

            responses = await self.client.fetch_all_responses(
                survey_id=survey_id,
                submission_status="completed",
                start_date=start_date,
                end_date=end_date,
            )
            last_response_date = await self.client.get_last_response_date()
            return {
                "responses": responses,
                "last_response_date": last_response_date,
                "survey_id": survey_id,
                "source": "live",
            }
        except httpx.HTTPStatusError as exc:
            logger.warning("Survey API HTTP error %s, fallback to mock", exc.response.status_code)
        except httpx.RequestError as exc:
            logger.warning("Survey API request error %s, fallback to mock", str(exc))
        except Exception as exc:
            logger.warning("Survey API unexpected error %s, fallback to mock", str(exc))

        return generate_mock_survey_api_payload()
