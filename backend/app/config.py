from __future__ import annotations

import os
from dataclasses import dataclass

from dotenv import load_dotenv

load_dotenv()


@dataclass
class Settings:
    app_name: str = "NUMU Policy Analytics API"
    survey_api_base_url: str = os.getenv("SURVEY_API_BASE_URL", "https://numu-survey.codeforlebanon.com")
    survey_api_key: str = os.getenv("SURVEY_API_KEY", "")
    survey_slug: str = os.getenv("SURVEY_SLUG", "numu-registration")
    survey_id: str | None = os.getenv("SURVEY_ID") or None
    use_mock_data: bool = os.getenv("USE_MOCK_DATA", "true").lower() == "true"
    request_timeout_seconds: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "20"))
    request_retries: int = int(os.getenv("REQUEST_RETRIES", "2"))
    cache_ttl_seconds: int = int(os.getenv("CACHE_TTL_SECONDS", "180"))


settings = Settings()
