import pytest

from app.services.learner_service import LearnerService, ListOptions, QueryFilters


@pytest.mark.asyncio
async def test_dissemination_returns_channel_counts() -> None:
    service = LearnerService()
    await service.load()
    result = service.dissemination(QueryFilters())
    assert result["registrations_by_channel"]
    assert any(item["count"] > 0 for item in result["registrations_by_channel"])


@pytest.mark.asyncio
async def test_geography_underrepresented_available() -> None:
    service = LearnerService()
    await service.load()
    result = service.geography(QueryFilters())
    assert "underrepresented_regions" in result


@pytest.mark.asyncio
async def test_learners_list_pagination_and_search() -> None:
    service = LearnerService()
    await service.load()
    page_1 = service.learners_list(QueryFilters(), ListOptions(page=1, page_size=5, sort_by="name", sort_order="asc"))
    assert page_1["page"] == 1
    assert page_1["page_size"] == 5
    assert len(page_1["items"]) == 5

    first_name = page_1["items"][0]["name"]
    searched = service.learners_list(QueryFilters(), ListOptions(search=first_name, page_size=50))
    assert any(item["name"] == first_name for item in searched["items"])
