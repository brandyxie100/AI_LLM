"""Integration tests for parser fix-it API."""

import pytest


@pytest.mark.asyncio
async def test_parser_fixit_endpoint_returns_parsed_names(client) -> None:
    """Parser fix-it API parses messy LLM output into a name list."""
    response = await client.post(
        "/api/v1/ai/parser/fix",
        json={"raw_output": "名字：星星，月亮，太阳"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["names"] == ["星星", "月亮", "太阳"]
    assert data["strategy"] == "labeled_list"
    assert len(data["trace"]) >= 4
