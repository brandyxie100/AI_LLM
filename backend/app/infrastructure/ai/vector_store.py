"""In-memory vector store for MVP RAG."""

import math
import re
from hashlib import sha256

import numpy as np

from app.domain.ai_tutor.value_objects import RetrievalEvidence
from app.domain.content.entities import RagChunk


def _tokenize(text: str) -> list[str]:
    """Simple tokenizer for Chinese and English."""
    tokens = re.findall(r"[\u4e00-\u9fff]+|[a-zA-Z]+|\d+", text.lower())
    return tokens if tokens else [text.lower()]


def _embed(text: str, dim: int = 64) -> list[float]:
    """Deterministic bag-of-words style embedding for demo (no API needed)."""
    vec = np.zeros(dim, dtype=np.float64)
    for token in _tokenize(text):
        h = int(sha256(token.encode()).hexdigest(), 16)
        idx = h % dim
        vec[idx] += 1.0
    norm = math.sqrt(float(np.dot(vec, vec)))
    if norm > 0:
        vec = vec / norm
    return [float(x) for x in vec.tolist()]


def _cosine(a: list[float], b: list[float]) -> float:
    """Cosine similarity between two vectors."""
    va = np.array(a)
    vb = np.array(b)
    denom = float(np.linalg.norm(va) * np.linalg.norm(vb))
    if denom == 0:
        return 0.0
    return float(np.dot(va, vb) / denom)


class InMemoryVectorStore:
    """Simple vector store for kid-safe RAG demo."""

    def __init__(self) -> None:
        self._chunks: list[RagChunk] = []

    def add_documents(
        self, tenant_id: str, documents: list[tuple[str, str, str]]
    ) -> None:
        """Add documents as chunks. Tuple: (doc_id, title, content)."""
        for doc_id, title, content in documents:
            for idx, piece in enumerate(_split_text(content)):
                chunk_id = f"{doc_id}-chunk-{idx}"
                self._chunks.append(
                    RagChunk(
                        id=chunk_id,
                        document_id=doc_id,
                        tenant_id=tenant_id,
                        content=f"[{title}] {piece}",
                        embedding=_embed(piece),
                    )
                )

    def search(
        self, tenant_id: str, query: str, top_k: int = 3
    ) -> list[RetrievalEvidence]:
        """Similarity search scoped by tenant."""
        query_vec = _embed(query)
        scored: list[tuple[float, RagChunk]] = []
        for chunk in self._chunks:
            if chunk.tenant_id != tenant_id:
                continue
            score = _cosine(query_vec, chunk.embedding)
            scored.append((score, chunk))
        scored.sort(key=lambda x: x[0], reverse=True)
        results: list[RetrievalEvidence] = []
        for score, chunk in scored[:top_k]:
            title = chunk.content.split("]")[0].replace("[", "")
            results.append(
                RetrievalEvidence(
                    chunk_id=chunk.id,
                    content=chunk.content,
                    score=round(score, 4),
                    document_title=title,
                )
            )
        return results


def _split_text(text: str, chunk_size: int = 120) -> list[str]:
    """Split text into kid-sized chunks."""
    sentences = re.split(r"[。！？\n]", text)
    chunks: list[str] = []
    current = ""
    for sentence in sentences:
        sentence = sentence.strip()
        if not sentence:
            continue
        if len(current) + len(sentence) <= chunk_size:
            current = f"{current}{sentence}。" if current else f"{sentence}。"
        else:
            if current:
                chunks.append(current)
            current = f"{sentence}。"
    if current:
        chunks.append(current)
    return chunks if chunks else [text]
