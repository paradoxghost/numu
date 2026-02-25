import os

from dotenv import load_dotenv

load_dotenv()


class Settings:
    survey_api_base_url: str = os.getenv("SURVEY_API_BASE_URL", "https://numu-survey.codeforlebanon.com")
    survey_api_key: str = os.getenv("SURVEY_API_KEY", "")
    use_mock_data: bool = os.getenv("USE_MOCK_DATA", "true").lower() == "true"
    request_timeout_seconds: int = int(os.getenv("REQUEST_TIMEOUT_SECONDS", "15"))
    cache_ttl_seconds: int = int(os.getenv("CACHE_TTL_SECONDS", "300"))


settings = Settings()
