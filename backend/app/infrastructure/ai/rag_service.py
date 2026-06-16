"""RAG query service with evidence and kid-safe answers."""

import time

from langchain_core.prompts import PromptTemplate

from app.config import settings
from app.domain.ai_tutor.value_objects import ChainTraceStep, RagQueryResult
from app.infrastructure.ai.llm_provider import invoke_chat_with_fallback
from app.infrastructure.ai.safety import (
    KID_SYSTEM_PROMPT,
    check_input_safe,
    sanitize_for_kids,
)
from app.infrastructure.ai.token_usage import extract_token_usage
from app.infrastructure.ai.vector_store import InMemoryVectorStore

RAG_KNOWLEDGE_BASE: list[tuple[str, str, str]] = [
    (
        "doc-llm-basics",
        "什么是大语言模型",
        "大语言模型就像一个读过很多书的聪明助手。"
        "它通过阅读大量文字来学习语言规律。"
        "当你问它问题时，它会根据学过的知识来回答。"
        "温度参数就像创意开关：温度低回答更稳定，温度高回答更有创意。",
    ),
    (
        "doc-prompt",
        "什么是提示词",
        "提示词就是你给AI的指令或问题。"
        "好的提示词要清楚、具体，最好有例子。"
        "比如：请用三个词描述太阳，就像描述一个温暖的朋友。"
        "提示词越清楚，AI的回答就越符合你的期望。",
    ),
    (
        "doc-rag",
        "什么是RAG检索增强",
        "RAG是检索增强生成的缩写。"
        "AI先从知识库中找到相关的资料片段，再基于这些资料来回答。"
        "这样回答更准确，就像开卷考试一样。"
        "步骤是：文档切块、向量化、检索相似内容、生成答案。",
    ),
    (
        "doc-chain",
        "什么是LangChain链",
        "LangChain链是把多个步骤串联起来。"
        "比如：提示词模板 → 大模型 → 输出解析器。"
        "每一步的输出是下一步的输入。"
        "链让AI应用像工厂流水线一样有条理。",
    ),
]

MOCK_ANSWERS: dict[str, str] = {
    "大语言模型": "大语言模型是一个读过很多书的AI助手，它能理解你的话并给出回答！📚",
    "提示词": "提示词就是你告诉AI要做什么的指令，越清楚越好！✏️",
    "RAG": "RAG让AI先查资料再回答，就像开卷考试，答案更准确！🔍",
    "链": "LangChain链把提示词、模型、解析器像积木一样拼在一起！🔗",
}


class RagService:
    """RAG pipeline for kid education content."""

    def __init__(self, vector_store: InMemoryVectorStore | None = None) -> None:
        self._store = vector_store or InMemoryVectorStore()
        self._initialized = False

    def _ensure_seeded(self, tenant_id: str) -> None:
        """Load knowledge base once per tenant."""
        if self._initialized:
            return
        self._store.add_documents(tenant_id, RAG_KNOWLEDGE_BASE)
        self._initialized = True

    async def query(self, tenant_id: str, question: str) -> RagQueryResult:
        """Run RAG query with retrieval evidence."""
        is_safe, reason = check_input_safe(question)
        if not is_safe:
            raise ValueError(reason)

        self._ensure_seeded(tenant_id)
        trace: list[ChainTraceStep] = []

        retrieve_start = time.perf_counter()
        evidence = self._store.search(tenant_id, question, top_k=3)
        context = "\n".join(e.content for e in evidence)
        trace.append(
            ChainTraceStep(
                step="retrieve",
                label="检索器 Retriever",
                input_data=question,
                output_data=context or "(无匹配)",
                duration_ms=int((time.perf_counter() - retrieve_start) * 1000),
            )
        )

        used_mock = settings.use_mock_llm
        llm_start = time.perf_counter()
        token_usage: int | None = None
        llm_provider: str | None = None
        if used_mock:
            answer = _mock_answer(question, context)
        else:
            prompt = (
                f"{KID_SYSTEM_PROMPT}\n\n"
                f"参考资料：\n{context}\n\n"
                f"学生问题：{question}\n"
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
                input_data=context[:200],
                output_data=answer[:200],
                duration_ms=int((time.perf_counter() - llm_start) * 1000),
                token_usage=token_usage,
            )
        )

        return RagQueryResult(
            answer=sanitize_for_kids(answer),
            question=question,
            evidence=evidence,
            trace=trace,
            used_mock=used_mock,
            llm_provider=llm_provider,
        )


def _mock_answer(question: str, context: str) -> str:
    """Pick a demo answer based on keywords."""
    for key, answer in MOCK_ANSWERS.items():
        if key in question or key in context:
            return answer
    if context:
        return f"根据资料，{context[:80]}... 希望这能帮到你！🌟"
    return "让我再查查资料，你可以换个方式问问我哦！🤔"
