from pydantic import BaseModel


class ApiMeta(BaseModel):
    total_records: int
    last_updated: str | None = None
    cache_loaded_at: str | None = None


class PaginationMeta(BaseModel):
    page: int
    limit: int
    total: int
    total_pages: int
