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
    assert data["used_mock_embeddings"] is True


@pytest.mark.asyncio
async def test_list_lessons_returns_seven_modules(client) -> None:
    """Lessons API returns modules including semantic search and rag agent."""
    response = await client.get(
        "/api/v1/lessons",
        headers={"X-Tenant-Id": "demo-tenant-001"},
    )
    assert response.status_code == 200
    lessons = response.json()
    assert len(lessons) == 7


@pytest.mark.asyncio
async def test_rag_agent_chat_endpoint_returns_tool_calls(client) -> None:
    """RAG Agent API returns answer with tool-call trace in demo mode."""
    response = await client.post(
        "/api/v1/ai/rag-agent/chat",
        json={"message": "什么是RAG？"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["answer"]
    assert data["used_mock"] is True
    assert len(data["tool_calls"]) >= 1
    assert data["tool_calls"][0]["name"] == "search_knowledge_base"


@pytest.mark.asyncio
async def test_code_snippets_api_returns_openai_example(client) -> None:
    """Code snippets API returns reference source for OpenAI integration."""
    response = await client.get("/api/v1/code-snippets/2.1")
    assert response.status_code == 200
    data = response.json()
    assert data["id"] == "2.1"
    assert "ChatOpenAI" in data["code"]


@pytest.mark.asyncio
async def test_lesson_detail_includes_code_snippets(client) -> None:
    """Lesson detail includes attached reference code."""
    response = await client.get(
        "/api/v1/lessons/lesson-naming-master",
        headers={"X-Tenant-Id": "demo-tenant-001"},
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data["code_snippets"]) == 3
