"""Tests for RAG service and vector store."""

import pytest

from app.infrastructure.ai.rag_service import RagService
from app.infrastructure.ai.vector_store import InMemoryVectorStore, _cosine, _embed


def test_embed_when_text_provided_returns_normalized_vector() -> None:
    """Embedding produces unit-length vector."""
    vec = _embed("大语言模型")
    assert len(vec) == 64
    assert _cosine(vec, vec) == pytest.approx(1.0, abs=1e-5)


def test_vector_store_search_when_tenant_matches_returns_evidence() -> None:
    """Vector store returns relevant chunks for tenant."""
    store = InMemoryVectorStore()
    store.add_documents(
        "tenant-a",
        [("d1", "RAG", "RAG是检索增强生成，先找资料再回答。")],
    )
    results = store.search("tenant-a", "什么是RAG", top_k=1)
    assert len(results) == 1
    assert "RAG" in results[0].content


@pytest.mark.tenant_isolation
def test_vector_store_search_tenant_a_cannot_see_tenant_b_data() -> None:
    """Tenant B data is not returned for tenant A queries."""
    store = InMemoryVectorStore()
    store.add_documents(
        "tenant-a",
        [("d1", "Secret A", "Tenant A secret content.")],
    )
    store.add_documents(
        "tenant-b",
        [("d2", "Secret B", "Tenant B secret content.")],
    )
    results = store.search("tenant-a", "secret", top_k=5)
    for item in results:
        assert "Tenant B" not in item.content


@pytest.mark.asyncio
async def test_rag_query_when_valid_question_returns_answer_with_evidence() -> None:
    """RAG query returns grounded answer and evidence."""
    service = RagService()
    result = await service.query("demo-tenant", "什么是RAG？")
    assert result.answer
    assert len(result.evidence) >= 1
    assert result.used_mock is True
    assert result.used_mock_embeddings is True
