"""Integration tests for AI tutor API."""

import pytest


@pytest.mark.asyncio
async def test_naming_master_endpoint_returns_trace(client) -> None:
    """Naming master API returns chain trace."""
    response = await client.post(
        "/api/v1/ai/naming-master",
        json={"country": "中国", "boy_example": "狗蛋", "girl_example": "翠花"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data["names"]) >= 1
    assert len(data["trace"]) == 3


@pytest.mark.asyncio
async def test_rag_query_endpoint_returns_evidence(client) -> None:
    """RAG API returns answer with evidence."""
    response = await client.post(
        "/api/v1/ai/rag/query",
        json={"question": "什么是大语言模型？"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["answer"]
    assert len(data["evidence"]) >= 1


@pytest.mark.asyncio
async def test_list_lessons_returns_three_modules(client) -> None:
    """Lessons API returns MVP course modules."""
    response = await client.get(
        "/api/v1/lessons",
        headers={"X-Tenant-Id": "demo-tenant-001"},
    )
    assert response.status_code == 200
    lessons = response.json()
    assert len(lessons) == 3
