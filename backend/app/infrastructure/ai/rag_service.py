"""RAG query service with evidence and kid-safe answers."""

import time

from app.config import settings
from app.domain.ai_tutor.value_objects import ChainTraceStep, RagQueryResult
from app.infrastructure.ai.llm_provider import invoke_chat_with_fallback
from app.infrastructure.ai.safety import (
    KID_SYSTEM_PROMPT,
    check_input_safe,
    sanitize_for_kids,
)
from app.infrastructure.ai.semantic_search import SemanticSearchService
from app.infrastructure.ai.token_usage import extract_token_usage

MOCK_ANSWERS: dict[str, str] = {
    "大语言模型": "大语言模型是一个读过很多书的AI助手，它能理解你的话并给出回答！📚",
    "提示词": "提示词就是你告诉AI要做什么的指令，越清楚越好！✏️",
    "RAG": "RAG让AI先查资料再回答，就像开卷考试，答案更准确！🔍",
    "链": "LangChain链把提示词、模型、解析器像积木一样拼在一起！🔗",
}


class RagService:
    """RAG pipeline: semantic retrieve (shared with Lesson 6) → generate."""

    def __init__(
        self,
        semantic_search: SemanticSearchService | None = None,
    ) -> None:
        self._semantic_search = semantic_search or SemanticSearchService()

    async def query(self, tenant_id: str, question: str) -> RagQueryResult:
        """Run RAG query with retrieval evidence from semantic search."""
        is_safe, reason = check_input_safe(question)
        if not is_safe:
            raise ValueError(reason)

        safe_question = sanitize_for_kids(question)
        trace: list[ChainTraceStep] = []

        retrieve_start = time.perf_counter()
        search_result = await self._semantic_search.search(
            tenant_id=tenant_id,
            query=safe_question,
            mode="semantic",
            top_k=3,
        )
        evidence = search_result.semantic_results
        context = "\n".join(e.content for e in evidence)
        retriever_suffix = (
            " · 演示向量"
            if search_result.used_mock_embeddings
            else " · OpenAI Embeddings"
        )
        trace.append(
            ChainTraceStep(
                step="retrieve",
                label=f"检索器 Retriever (语义搜索){retriever_suffix}",
                explanation=(
                    "与第六课相同的语义检索：先把问题变成向量，"
                    "再按相似度从知识库找资料片段。"
                    "配置 API Key 后自动使用真实 Embeddings。"
                ),
                input_data=safe_question,
                output_data=context or "(无匹配)",
                duration_ms=int((time.perf_counter() - retrieve_start) * 1000),
            )
        )

        used_mock = settings.use_mock_llm
        llm_start = time.perf_counter()
        token_usage: int | None = None
        llm_provider: str | None = None
        if used_mock:
            answer = _mock_answer(safe_question, context)
        else:
            prompt = (
                f"{KID_SYSTEM_PROMPT}\n\n"
                f"参考资料：\n{context}\n\n"
                f"学生问题：{safe_question}\n"
                "请基于参考资料用简单中文回答，不超过100字。"
            )
            chat_result = await invoke_chat_with_fallback([("human", prompt)])
            answer = chat_result.content
            llm_provider = chat_result.provider_label
            token_usage = extract_token_usage(chat_result.response)

        trace.append(
            ChainTraceStep(
                step="generate",
                label="生成器 Generator"
                + (
                    " (演示模式)"
                    if used_mock
                    else f" ({llm_provider})"
                ),
                explanation="把检索到的资料交给大模型，生成基于证据的回答。",
                input_data=context[:200],
                output_data=answer[:200],
                duration_ms=int((time.perf_counter() - llm_start) * 1000),
                token_usage=token_usage,
            )
        )

        return RagQueryResult(
            answer=sanitize_for_kids(answer),
            question=safe_question,
            evidence=evidence,
            trace=trace,
            used_mock=used_mock,
            llm_provider=llm_provider,
            used_mock_embeddings=search_result.used_mock_embeddings,
        )


def _mock_answer(question: str, context: str) -> str:
    """Pick a demo answer based on keywords."""
    for key, answer in MOCK_ANSWERS.items():
        if key in question or key in context:
            return answer
    if context:
        return f"根据资料，{context[:80]}... 希望这能帮到你！🌟"
    return "让我再查查资料，你可以换个方式问问我哦！🤔"
