"""Integration tests for LangChain events API."""

import pytest


@pytest.mark.asyncio
async def test_llm_events_invoke_endpoint_returns_answer(client) -> None:
    """Events API invoke mode returns answer in mock mode."""
    response = await client.post(
        "/api/v1/ai/events/run",
        json={"mode": "invoke", "question": "langchain是什么?"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["mode"] == "invoke"
    assert data["answer"]


@pytest.mark.asyncio
async def test_llm_events_astream_endpoint_returns_events(client) -> None:
    """Events API astream_events mode returns labeled events."""
    response = await client.post(
        "/api/v1/ai/events/run",
        json={"mode": "astream_events", "question": "介绍下LangChain"},
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["events"]
    assert data["events"][0]["event"]
