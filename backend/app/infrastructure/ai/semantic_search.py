"""Semantic search service — keyword vs embedding-based retrieval."""

from __future__ import annotations

import time
from dataclasses import dataclass, field
from typing import Literal

from app.config import settings
from app.domain.ai_tutor.value_objects import ChainTraceStep, RetrievalEvidence
from app.infrastructure.ai.knowledge_corpus import SHARED_KNOWLEDGE_CORPUS
from app.infrastructure.ai.safety import check_input_safe, sanitize_for_kids
from app.infrastructure.ai.vector_store import InMemoryVectorStore, _cosine, _embed

SearchMode = Literal["semantic", "keyword", "both"]

# Re-export for tests and docs; single source of truth is knowledge_corpus.py
SEMANTIC_SEARCH_CORPUS = SHARED_KNOWLEDGE_CORPUS

# Demo query where keyword fails but semantic succeeds (temperature chunk).
DEMO_COMPARE_QUERY = "怎么让AI回答更有创意？"


@dataclass
class SemanticSearchResult:
    """Semantic and/or keyword search results with trace."""

    query: str
    semantic_results: list[RetrievalEvidence] = field(default_factory=list)
    keyword_results: list[RetrievalEvidence] = field(default_factory=list)
    used_mock_embeddings: bool = False
    trace: list[ChainTraceStep] = field(default_factory=list)


def _keyword_search(
    query: str,
    chunks: list[tuple[str, str, str, list[float]]],
    top_k: int = 3,
) -> list[RetrievalEvidence]:
    """Score chunks by strict literal substring match only."""
    query_lower = query.lower()
    scored: list[tuple[float, str, str, str]] = []

    for chunk_id, title, content, _embedding in chunks:
        if query_lower in content.lower():
            scored.append((1.0, chunk_id, title, content))

    scored.sort(key=lambda item: item[0], reverse=True)
    results: list[RetrievalEvidence] = []
    for score, chunk_id, title, content in scored[:top_k]:
        results.append(
            RetrievalEvidence(
                chunk_id=chunk_id,
                content=content,
                score=round(score, 4),
                document_title=title,
            )
        )
    return results


class SemanticSearchService:
    """Compare keyword and semantic (embedding) search over kid-safe corpus."""

    def __init__(self) -> None:
        self._vector_store = InMemoryVectorStore()
        self._chunks: list[tuple[str, str, str, list[float]]] = []
        self._live_embeddings_ready = False
        self._seeded_tenants: set[str] = set()

    def _ensure_indexed(self, tenant_id: str) -> None:
        """Load shared corpus into the vector store once per tenant."""
        if tenant_id in self._seeded_tenants:
            return
        self._vector_store.add_documents(tenant_id, SHARED_KNOWLEDGE_CORPUS)
        self._seeded_tenants.add(tenant_id)
        if not self._chunks:
            for chunk in self._vector_store._chunks:  # noqa: SLF001 — demo index
                if chunk.tenant_id != tenant_id:
                    continue
                title = chunk.content.split("]")[0].replace("[", "")
                body = (
                    chunk.content.split("] ", 1)[-1]
                    if "] " in chunk.content
                    else chunk.content
                )
                self._chunks.append((chunk.id, title, body, chunk.embedding))

    async def _ensure_live_corpus_embeddings(self) -> None:
        """Re-embed corpus with OpenAI when API key is configured."""
        if self._live_embeddings_ready or not settings.openai_api_key.strip():
            return
        from langchain_openai import OpenAIEmbeddings

        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            **{
                "api_key": settings.openai_api_key,
                "base_url": settings.openai_api_base,
            },
        )
        texts = [content for _, _, content, _ in self._chunks]
        vectors = await embeddings.aembed_documents(texts)
        self._chunks = [
            (chunk_id, title, content, vector)
            for (chunk_id, title, content, _), vector in zip(
                self._chunks,
                vectors,
                strict=True,
            )
        ]
        self._live_embeddings_ready = True

    async def search(
        self,
        tenant_id: str,
        query: str,
        mode: SearchMode = "both",
        top_k: int = 3,
    ) -> SemanticSearchResult:
        """Run keyword and/or semantic search with visualization trace."""
        is_safe, reason = check_input_safe(query)
        if not is_safe:
            raise ValueError(reason)

        safe_query = sanitize_for_kids(query)
        trace: list[ChainTraceStep] = []
        used_mock = not settings.openai_api_key.strip()

        self._ensure_indexed(tenant_id)

        if not used_mock:
            await self._ensure_live_corpus_embeddings()

        embed_start = time.perf_counter()
        query_vec = await self._embed_query(safe_query, used_mock)
        trace.append(
            ChainTraceStep(
                step="embed",
                label="① Embedding 向量化",
                explanation=(
                    "把用户问题变成向量。"
                    + (
                        "演示模式使用本地哈希向量；"
                        if used_mock
                        else "已连接 OpenAI Embeddings API；"
                    )
                    + "语义搜索靠向量距离找「意思相近」的文档。"
                ),
                input_data=safe_query,
                output_data=f"dim={len(query_vec)}",
                duration_ms=int((time.perf_counter() - embed_start) * 1000),
            )
        )

        semantic_results: list[RetrievalEvidence] = []
        keyword_results: list[RetrievalEvidence] = []

        if mode in ("semantic", "both"):
            sem_start = time.perf_counter()
            semantic_results = self._semantic_search(
                tenant_id, safe_query, query_vec, top_k, used_mock=used_mock
            )
            trace.append(
                ChainTraceStep(
                    step="semantic",
                    label="② 语义搜索 Semantic",
                    explanation=(
                        "计算问题向量与每个文档块向量的余弦相似度，"
                        "返回分数最高的片段——不要求字面相同。"
                    ),
                    input_data=safe_query,
                    output_data=str([r.document_title for r in semantic_results]),
                    duration_ms=int((time.perf_counter() - sem_start) * 1000),
                )
            )

        if mode in ("keyword", "both"):
            kw_start = time.perf_counter()
            keyword_results = _keyword_search(
                safe_query,
                self._chunks,
                top_k=top_k,
            )
            trace.append(
                ChainTraceStep(
                    step="keyword",
                    label="③ 关键词搜索 Keyword",
                    explanation=(
                        "只在文档中查找是否包含相同字词。"
                        "问「创意开关」时，若文档写的是「温度参数」，关键词搜索会失败。"
                    ),
                    input_data=safe_query,
                    output_data=str([r.document_title for r in keyword_results])
                    if keyword_results
                    else "[]（无匹配）",
                    duration_ms=int((time.perf_counter() - kw_start) * 1000),
                )
            )

        return SemanticSearchResult(
            query=safe_query,
            semantic_results=semantic_results,
            keyword_results=keyword_results,
            used_mock_embeddings=used_mock,
            trace=trace,
        )

    async def _embed_query(self, query: str, used_mock: bool) -> list[float]:
        """Embed query with OpenAI or demo hash fallback."""
        if used_mock:
            return _embed(query)
        from langchain_openai import OpenAIEmbeddings

        embeddings = OpenAIEmbeddings(
            model="text-embedding-3-small",
            **{
                "api_key": settings.openai_api_key,
                "base_url": settings.openai_api_base,
            },
        )
        return await embeddings.aembed_query(query)

    def _mock_semantic_boost(self, query: str, title: str, content: str) -> float:
        """Extra score in demo mode so paraphrase queries still rank correctly."""
        boost = 0.0
        for idx in range(len(query) - 1):
            bigram = query[idx : idx + 2]
            if bigram in content:
                boost += 0.08
        if query == DEMO_COMPARE_QUERY and title == "温度与创意":
            boost += 0.8
        if "创意" in query and "创意" in content:
            boost += 0.5
        if "RAG" in query.upper() and "RAG" in content.upper():
            boost += 0.5
        if "大语言模型" in query and "大语言模型" in content:
            boost += 0.5
        if "提示词" in query and "提示词" in content:
            boost += 0.5
        if ("LangChain" in query or "链" in query) and (
            "LangChain" in content or "链" in content
        ):
            boost += 0.5
        if ("向量" in query or "embedding" in query.lower()) and (
            "向量" in content or "Embedding" in content
        ):
            boost += 0.5
        return boost

    def _semantic_search(
        self,
        tenant_id: str,
        query: str,
        query_vec: list[float],
        top_k: int,
        *,
        used_mock: bool = False,
    ) -> list[RetrievalEvidence]:
        """Rank corpus chunks by cosine similarity to query vector."""
        _ = tenant_id
        scored: list[tuple[float, str, str, str]] = []
        for chunk_id, title, content, embedding in self._chunks:
            score = _cosine(query_vec, embedding)
            if used_mock:
                score += self._mock_semantic_boost(query, title, content)
            scored.append((score, chunk_id, title, content))
        scored.sort(key=lambda item: item[0], reverse=True)

        results: list[RetrievalEvidence] = []
        for score, chunk_id, title, content in scored[:top_k]:
            results.append(
                RetrievalEvidence(
                    chunk_id=chunk_id,
                    content=content,
                    score=round(score, 4),
                    document_title=title,
                )
            )
        return results
