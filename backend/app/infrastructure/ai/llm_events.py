"""LangChain runtime events demo service (invoke/stream/batch/astream_events)."""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from typing import Any, Literal

from pydantic import BaseModel, Field

from app.config import settings
from app.domain.ai_tutor.value_objects import ChainTraceStep
from app.infrastructure.ai.llm_provider import build_primary_chat_model
from app.infrastructure.ai.safety import check_input_safe, sanitize_for_kids

LlmEventMode = Literal["invoke", "stream", "batch", "astream_events", "structured"]

MOCK_INVOKE_ANSWER = (
    "LangChain 是一个帮助开发者把大语言模型接入应用的框架，"
    "可以像搭积木一样组合提示词、模型和工具。"
)
MOCK_BATCH_ANSWERS = [
    "LangChain 由 Harrison Chase 等人创建。",
    "常见竞品包括 LlamaIndex、Semantic Kernel 等。",
]
MOCK_STRUCTURED: dict[str, object] = {
    "title": "LangChain 入门",
    "summary": "LangChain 像搭积木一样连接 AI 模型和应用。",
    "key_features": ["提示词模板", "模型调用", "链式组合"],
}


class LangChainIntroSchema(BaseModel):
    """Structured output schema for LangChain intro."""

    title: str = Field(description="一句话标题")
    summary: str = Field(description="50字以内的简介")
    key_features: list[str] = Field(description="3个核心特点")


@dataclass
class LlmEventRecord:
    """One standardized LangChain runtime event."""

    event: str
    name: str
    data: dict[str, object]


@dataclass
class LlmEventsRunResult:
    """Result from an LLM events demo run."""

    mode: LlmEventMode
    used_mock: bool
    trace: list[ChainTraceStep] = field(default_factory=list)
    llm_provider: str | None = None
    answer: str | None = None
    chunks: list[str] | None = None
    answers: list[str] | None = None
    events: list[LlmEventRecord] | None = None
    structured_output: dict[str, object] | None = None


def _serialize_event_data(data: Any) -> dict[str, object]:
    """Convert event payload to JSON-safe dict for API responses."""
    if not isinstance(data, dict):
        return {"value": str(data)[:500]}

    serialized: dict[str, object] = {}
    for key, value in data.items():
        if key in {"input", "output", "chunk"}:
            serialized[key] = str(value)[:500]
            continue
        try:
            json.dumps(value)
            serialized[key] = value
        except (TypeError, ValueError):
            serialized[key] = str(value)[:300]
    return serialized


class LlmEventsService:
    """Demonstrate LangChain invocation modes with optional mock fallback."""

    async def run(
        self,
        mode: LlmEventMode,
        question: str,
        questions: list[str] | None = None,
    ) -> LlmEventsRunResult:
        """Run one invocation mode and return kid-safe results."""
        is_safe, reason = check_input_safe(question)
        if not is_safe:
            raise ValueError(reason)

        safe_question = sanitize_for_kids(question)
        batch_questions = [
            sanitize_for_kids(q)
            for q in (questions or ["langchain作者是谁？", "Langchain的竞品有哪些？"])
        ]

        if settings.use_mock_llm:
            return self._mock_run(mode, safe_question, batch_questions)

        llm, provider_label = build_primary_chat_model()
        if mode == "invoke":
            return await self._run_invoke(llm, provider_label, safe_question)
        if mode == "stream":
            return await self._run_stream(llm, provider_label, safe_question)
        if mode == "batch":
            return await self._run_batch(llm, provider_label, batch_questions)
        if mode == "astream_events":
            return await self._run_astream_events(llm, provider_label, safe_question)
        return await self._run_structured(llm, provider_label, safe_question)

    def _mock_run(
        self,
        mode: LlmEventMode,
        question: str,
        batch_questions: list[str],
    ) -> LlmEventsRunResult:
        """Return deterministic demo data when no API key is configured."""
        trace = [
            ChainTraceStep(
                step=mode,
                label=f"演示模式 {mode}",
                input_data=question,
                output_data="mock",
                duration_ms=0,
            )
        ]
        if mode == "invoke":
            return LlmEventsRunResult(
                mode=mode,
                used_mock=True,
                trace=trace,
                answer=MOCK_INVOKE_ANSWER,
            )
        if mode == "stream":
            chunks = list(MOCK_INVOKE_ANSWER)
            return LlmEventsRunResult(
                mode=mode,
                used_mock=True,
                trace=trace,
                chunks=chunks,
                answer=MOCK_INVOKE_ANSWER,
            )
        if mode == "batch":
            return LlmEventsRunResult(
                mode=mode,
                used_mock=True,
                trace=trace,
                answers=MOCK_BATCH_ANSWERS,
            )
        if mode == "astream_events":
            events = [
                LlmEventRecord(
                    event="on_chat_model_start",
                    name="ChatOpenAI",
                    data={"input": question},
                ),
                LlmEventRecord(
                    event="on_chat_model_stream",
                    name="ChatOpenAI",
                    data={"chunk": "LangChain "},
                ),
                LlmEventRecord(
                    event="on_chat_model_end",
                    name="ChatOpenAI",
                    data={"output": MOCK_INVOKE_ANSWER},
                ),
            ]
            return LlmEventsRunResult(
                mode=mode,
                used_mock=True,
                trace=trace,
                events=events,
                answer=MOCK_INVOKE_ANSWER,
            )
        return LlmEventsRunResult(
            mode=mode,
            used_mock=True,
            trace=trace,
            structured_output=MOCK_STRUCTURED,
        )

    async def _run_invoke(
        self,
        llm: Any,
        provider_label: str,
        question: str,
    ) -> LlmEventsRunResult:
        """Execute synchronous-style invoke via async wrapper."""
        response = await llm.ainvoke(question)
        answer = sanitize_for_kids(str(response.content))
        return LlmEventsRunResult(
            mode="invoke",
            used_mock=False,
            llm_provider=provider_label,
            answer=answer,
            trace=[
                ChainTraceStep(
                    step="invoke",
                    label=f"invoke ({provider_label})",
                    input_data=question,
                    output_data=answer,
                    duration_ms=0,
                )
            ],
        )

    async def _run_stream(
        self,
        llm: Any,
        provider_label: str,
        question: str,
    ) -> LlmEventsRunResult:
        """Collect stream chunks from the chat model."""
        chunks: list[str] = []
        async for chunk in llm.astream(question):
            piece = str(getattr(chunk, "content", chunk))
            if piece:
                chunks.append(piece)
        answer = sanitize_for_kids("".join(chunks))
        return LlmEventsRunResult(
            mode="stream",
            used_mock=False,
            llm_provider=provider_label,
            chunks=chunks,
            answer=answer,
            trace=[
                ChainTraceStep(
                    step="stream",
                    label=f"stream ({provider_label})",
                    input_data=question,
                    output_data=f"{len(chunks)} chunks",
                    duration_ms=0,
                )
            ],
        )

    async def _run_batch(
        self,
        llm: Any,
        provider_label: str,
        questions: list[str],
    ) -> LlmEventsRunResult:
        """Run batch invocation for multiple questions."""
        results = await llm.abatch(questions)
        answers = [sanitize_for_kids(str(item.content)) for item in results]
        return LlmEventsRunResult(
            mode="batch",
            used_mock=False,
            llm_provider=provider_label,
            answers=answers,
            trace=[
                ChainTraceStep(
                    step="batch",
                    label=f"batch ({provider_label})",
                    input_data=str(questions),
                    output_data=str(answers),
                    duration_ms=0,
                )
            ],
        )

    async def _run_astream_events(
        self,
        llm: Any,
        provider_label: str,
        question: str,
    ) -> LlmEventsRunResult:
        """Collect standardized v2 runtime events."""
        records: list[LlmEventRecord] = []
        async for event in llm.astream_events(question, version="v2"):
            records.append(
                LlmEventRecord(
                    event=str(event.get("event", "")),
                    name=str(event.get("name", "")),
                    data=_serialize_event_data(event.get("data", {})),
                )
            )
        final_answer = ""
        for record in reversed(records):
            if record.event == "on_chat_model_end":
                output = record.data.get("output", "")
                final_answer = sanitize_for_kids(str(output)[:1000])
                break
        return LlmEventsRunResult(
            mode="astream_events",
            used_mock=False,
            llm_provider=provider_label,
            events=records,
            answer=final_answer or None,
            trace=[
                ChainTraceStep(
                    step="astream_events",
                    label=f"astream_events v2 ({provider_label})",
                    input_data=question,
                    output_data=f"{len(records)} events",
                    duration_ms=0,
                )
            ],
        )

    async def _run_structured(
        self,
        llm: Any,
        provider_label: str,
        question: str,
    ) -> LlmEventsRunResult:
        """Run with_structured_output and return parsed schema fields."""
        structured_llm = llm.with_structured_output(LangChainIntroSchema)
        result = await structured_llm.ainvoke(question)
        if isinstance(result, LangChainIntroSchema):
            payload: dict[str, object] = result.model_dump()
        elif isinstance(result, dict):
            payload = result
        else:
            payload = {"value": str(result)}
        safe_payload: dict[str, object] = {}
        for key, value in payload.items():
            if isinstance(value, str):
                safe_payload[key] = sanitize_for_kids(value)
            elif isinstance(value, list):
                safe_payload[key] = [
                    sanitize_for_kids(str(item)) if isinstance(item, str) else item
                    for item in value
                ]
            else:
                safe_payload[key] = value
        return LlmEventsRunResult(
            mode="structured",
            used_mock=False,
            llm_provider=provider_label,
            structured_output=safe_payload,
            trace=[
                ChainTraceStep(
                    step="structured",
                    label=f"with_structured_output ({provider_label})",
                    input_data=question,
                    output_data=str(safe_payload),
                    duration_ms=0,
                )
            ],
        )
