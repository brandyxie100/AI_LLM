"""Tests for semantic search service."""

import pytest

from app.infrastructure.ai.semantic_search import (
    DEMO_COMPARE_QUERY,
    SemanticSearchService,
)


@pytest.mark.asyncio
async def test_search_both_modes_when_demo_query_semantic_finds_temperature() -> None:
    """Semantic search finds temperature doc when keyword search does not."""
    service = SemanticSearchService()
    result = await service.search(
        tenant_id="tenant-test",
        query=DEMO_COMPARE_QUERY,
        mode="both",
    )
    assert result.used_mock_embeddings is True
    assert len(result.semantic_results) >= 1
    assert result.semantic_results[0].document_title == "温度与创意"
    assert len(result.keyword_results) == 0


@pytest.mark.asyncio
async def test_search_semantic_mode_returns_trace_with_embed_step() -> None:
    """Semantic search trace includes embed and semantic steps."""
    service = SemanticSearchService()
    result = await service.search(
        tenant_id="tenant-test",
        query="什么是RAG",
        mode="semantic",
    )
    steps = {step.step for step in result.trace}
    assert "embed" in steps
    assert "semantic" in steps
    assert "keyword" not in steps
