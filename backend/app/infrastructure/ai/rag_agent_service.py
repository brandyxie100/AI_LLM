"""RAG Agent service — model decides when to call semantic search tool."""

from __future__ import annotations

import json
import time
from typing import Any

from langchain_core.messages import AIMessage, ToolMessage

from app.config import settings
from app.domain.ai_tutor.value_objects import (
    ChainTraceStep,
    RagAgentChatResult,
    ToolCallRecord,
)
from app.infrastructure.ai.llm_provider import build_primary_chat_model
from app.infrastructure.ai.rag_service import _mock_answer
from app.infrastructure.ai.safety import (
    check_input_safe,
    sanitize_for_kids,
)
from app.infrastructure.ai.semantic_search import SemanticSearchService

SEARCH_TOOL_NAME = "search_knowledge_base"

KID_AGENT_SYSTEM_PROMPT = (
    "你是小小AI探险家的助教，用简单中文回答小学生。"
    "打招呼或闲聊时直接友好回复，不要调用工具。"
    "当学生问课程知识（RAG、提示词、LangChain、大语言模型、温度、创意、"
    "Embedding 等）时，必须先调用 search_knowledge_base，"
    "再基于返回的资料回答，不超过80字。"
)

_GREETING_HINTS = ("你好", "您好", "嗨", "hello", "我是", "早上好", "下午好")


class RagAgentService:
    """Agent chat with optional knowledge-base search tool (Lesson 6 engine)."""

    def __init__(
        self,
        semantic_search: SemanticSearchService | None = None,
    ) -> None:
        self._semantic_search = semantic_search or SemanticSearchService()

    async def chat(self, tenant_id: str, message: str) -> RagAgentChatResult:
        """Run agent chat; model chooses direct answer vs search tool."""
        is_safe, reason = check_input_safe(message)
        if not is_safe:
            raise ValueError(reason)

        safe_message = sanitize_for_kids(message)
        if settings.use_mock_llm:
            return await self._mock_chat(tenant_id, safe_message)
        return await self._live_chat(tenant_id, safe_message)

    async def _mock_chat(
        self,
        tenant_id: str,
        message: str,
    ) -> RagAgentChatResult:
        """Demo agent: greetings skip search; knowledge questions call search tool."""
        trace: list[ChainTraceStep] = []
        decide_start = time.perf_counter()

        if _is_greeting(message):
            trace.append(
                ChainTraceStep(
                    step="agent",
                    label="Agent 决策 (演示模式)",
                    explanation="简单问候 → 直接回答，不查资料。",
                    input_data=message,
                    output_data="direct_answer",
                    duration_ms=int((time.perf_counter() - decide_start) * 1000),
                )
            )
            return RagAgentChatResult(
                answer="你好！很高兴认识你～我是小小AI探险家助教 🌟",
                message=message,
                tool_calls=[],
                trace=trace,
                used_mock=True,
            )

        tool_calls, tool_output, search_trace = await self._run_search_tool(
            tenant_id,
            message,
        )
        trace.extend(search_trace)
        trace.append(
            ChainTraceStep(
                step="agent",
                label="Agent 决策 (演示模式)",
                explanation="课程知识题 → 调用 search_knowledge_base。",
                input_data=message,
                output_data="call_search_tool",
                duration_ms=int((time.perf_counter() - decide_start) * 1000),
            )
        )

        answer = _mock_answer(message, tool_output)
        trace.append(
            ChainTraceStep(
                step="generate",
                label="生成回答 (演示模式)",
                explanation="基于 Tool 返回的资料生成 grounded 回答。",
                input_data=tool_output[:200],
                output_data=answer[:200],
                duration_ms=0,
            )
        )
        return RagAgentChatResult(
            answer=answer,
            message=message,
            tool_calls=tool_calls,
            trace=trace,
            used_mock=True,
        )

    async def _live_chat(
        self,
        tenant_id: str,
        message: str,
    ) -> RagAgentChatResult:
        """Live agent via create_agent and configured LLM."""
        from langchain.agents import create_agent
        from langchain.tools import tool

        llm, provider_label = build_primary_chat_model()
        search_service = self._semantic_search

        @tool  # type: ignore[untyped-decorator]
        async def search_knowledge_base(query: str) -> str:
            """在少儿 AI 课程知识库中做语义搜索。

            当学生问 RAG、提示词、LangChain、大语言模型、温度、创意、Embedding 等
            课程知识时使用。简单打招呼不要调用。
            """
            result = await search_service.search(
                tenant_id=tenant_id,
                query=query,
                mode="semantic",
                top_k=2,
            )
            if not result.semantic_results:
                return "未找到相关资料。"
            return "\n".join(
                f"- {item.document_title}: {item.content}"
                for item in result.semantic_results
            )

        agent = create_agent(
            model=llm,
            tools=[search_knowledge_base],
            system_prompt=KID_AGENT_SYSTEM_PROMPT,
        )

        start = time.perf_counter()
        result = await agent.ainvoke(
            {"messages": [{"role": "user", "content": message}]},
        )
        messages: list[Any] = result.get("messages", [])
        tool_calls = _extract_tool_calls(messages)
        answer = _extract_final_answer(messages)
        duration_ms = int((time.perf_counter() - start) * 1000)

        trace = [
            ChainTraceStep(
                step="agent",
                label=f"RAG Agent ({provider_label})",
                explanation=(
                    "模型自主决定：直接回答或调用 search_knowledge_base。"
                    "与第三课固定 retrieve→generate 不同。"
                ),
                input_data=message,
                output_data=(
                    "tool_calls="
                    + json.dumps([tc.name for tc in tool_calls], ensure_ascii=False)
                    if tool_calls
                    else "direct_answer"
                ),
                duration_ms=duration_ms,
            ),
        ]
        for tc in tool_calls:
            trace.append(
                ChainTraceStep(
                    step="tool",
                    label=f"Tool · {tc.name}",
                    explanation="Agent 调用第六课语义搜索引擎查资料。",
                    input_data=tc.input,
                    output_data=tc.output[:200],
                    duration_ms=0,
                )
            )

        return RagAgentChatResult(
            answer=sanitize_for_kids(answer),
            message=message,
            tool_calls=tool_calls,
            trace=trace,
            used_mock=False,
            llm_provider=provider_label,
        )

    async def _run_search_tool(
        self,
        tenant_id: str,
        query: str,
    ) -> tuple[list[ToolCallRecord], str, list[ChainTraceStep]]:
        """Execute semantic search as if the agent called the tool."""
        tool_start = time.perf_counter()
        search_result = await self._semantic_search.search(
            tenant_id=tenant_id,
            query=query,
            mode="semantic",
            top_k=2,
        )
        lines = [
            f"- {item.document_title}: {item.content}"
            for item in search_result.semantic_results
        ]
        tool_output = "\n".join(lines) if lines else "未找到相关资料。"
        trace = [
            ChainTraceStep(
                step="tool",
                label=f"Tool · {SEARCH_TOOL_NAME} (演示检索)",
                explanation=(
                    "封装第六课 SemanticSearchService。"
                    "演示模式使用简化向量；"
                    "配置 API Key 后走真实 LLM + Embeddings。"
                ),
                input_data=query,
                output_data=tool_output[:200],
                duration_ms=int((time.perf_counter() - tool_start) * 1000),
            ),
        ]
        tool_calls = [
            ToolCallRecord(
                name=SEARCH_TOOL_NAME,
                input=query,
                output=tool_output,
            ),
        ]
        return tool_calls, tool_output, trace


def _is_greeting(message: str) -> bool:
    """Return True when message looks like a simple greeting."""
    lowered = message.lower()
    if len(message) > 40:
        return False
    return any(hint in lowered for hint in _GREETING_HINTS)


def _extract_tool_calls(messages: list[Any]) -> list[ToolCallRecord]:
    """Parse AIMessage tool_calls and matching ToolMessage outputs."""
    pending: dict[str, tuple[str, str]] = {}
    records: list[ToolCallRecord] = []

    for msg in messages:
        if isinstance(msg, AIMessage) and msg.tool_calls:
            for call in msg.tool_calls:
                call_id = str(call.get("id", ""))
                name = str(call.get("name", SEARCH_TOOL_NAME))
                args = call.get("args", {})
                query = str(args.get("query", args))
                pending[call_id] = (name, query)
        if isinstance(msg, ToolMessage):
            call_id = str(msg.tool_call_id)
            name, query = pending.get(call_id, (SEARCH_TOOL_NAME, ""))
            records.append(
                ToolCallRecord(
                    name=name,
                    input=query,
                    output=str(msg.content),
                )
            )
    return records


def _extract_final_answer(messages: list[Any]) -> str:
    """Return the last assistant text message without pending tool calls."""
    for msg in reversed(messages):
        if isinstance(msg, AIMessage):
            content = msg.content
            if content and not msg.tool_calls:
                return str(content)
    return "让我再想想怎么回答你哦！🤔"
