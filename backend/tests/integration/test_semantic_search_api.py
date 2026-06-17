"""Integration tests for semantic search API."""

import pytest


@pytest.mark.asyncio
async def test_semantic_search_endpoint_returns_dual_results(client) -> None:
    """Semantic search API returns keyword and semantic result lists."""
    response = await client.post(
        "/api/v1/ai/semantic-search",
        json={"query": "怎么让AI回答更有创意？", "mode": "both"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["query"]
    assert len(data["semantic_results"]) >= 1
    assert data["used_mock_embeddings"] is True
    assert len(data["trace"]) >= 2
