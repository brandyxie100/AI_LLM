"""Tests for LangChain runtime events service."""

import pytest

from app.infrastructure.ai.llm_events import LlmEventsService


@pytest.mark.asyncio
async def test_run_invoke_when_mock_mode_returns_answer() -> None:
    """Events service returns mock invoke answer without API keys."""
    service = LlmEventsService()
    result = await service.run(mode="invoke", question="langchain是什么?")
    assert result.used_mock is True
    assert result.answer
    assert result.mode == "invoke"


@pytest.mark.asyncio
async def test_run_astream_events_when_mock_mode_returns_labeled_events() -> None:
    """Mock astream_events includes standardized event names."""
    service = LlmEventsService()
    result = await service.run(mode="astream_events", question="介绍下LangChain")
    assert result.events is not None
    event_names = {item.event for item in result.events}
    assert "on_chat_model_start" in event_names
    assert "on_chat_model_end" in event_names


@pytest.mark.asyncio
async def test_run_structured_when_mock_mode_returns_schema_fields() -> None:
    """Mock structured output returns title and key_features."""
    service = LlmEventsService()
    result = await service.run(mode="structured", question="介绍 LangChain")
    assert result.structured_output is not None
    assert "title" in result.structured_output
    assert "key_features" in result.structured_output
