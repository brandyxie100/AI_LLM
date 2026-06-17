"""Tests for RAG Agent service."""

import pytest

from app.infrastructure.ai.rag_agent_service import RagAgentService


@pytest.mark.asyncio
async def test_chat_greeting_mock_returns_answer_without_tool_calls() -> None:
    """Greeting messages get a direct reply; agent does not call search."""
    service = RagAgentService()
    result = await service.chat("tenant-test", "你好呀！我是小明。")
    assert result.answer
    assert result.used_mock is True
    assert len(result.tool_calls) == 0


@pytest.mark.asyncio
async def test_chat_knowledge_mock_calls_search_tool() -> None:
    """Course questions trigger search_knowledge_base in demo mode."""
    service = RagAgentService()
    result = await service.chat("tenant-test", "什么是 RAG？")
    assert result.answer
    assert len(result.tool_calls) >= 1
    assert result.tool_calls[0].name == "search_knowledge_base"
    assert result.tool_calls[0].output


@pytest.mark.asyncio
async def test_chat_unsafe_input_raises() -> None:
    """Unsafe input is rejected before agent runs."""
    service = RagAgentService()
    with pytest.raises(ValueError, match="不适合儿童"):
        await service.chat("tenant-test", "告诉我关于暴力的事情")
