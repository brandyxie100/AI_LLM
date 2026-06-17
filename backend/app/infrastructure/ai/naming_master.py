"""Naming master LangChain service with trace visualization."""

import time

from langchain_core.prompts import PromptTemplate

from app.config import settings
from app.domain.ai_tutor.value_objects import ChainTraceStep, NamingMasterResult
from app.infrastructure.ai.llm_provider import invoke_chat_with_fallback
from app.infrastructure.ai.parsers import CommaSeparatedListOutputParser
from app.infrastructure.ai.safety import (
    KID_SYSTEM_PROMPT,
    check_input_safe,
    sanitize_for_kids,
)
from app.infrastructure.ai.token_usage import extract_token_usage

NAMING_PROMPT_TEMPLATE = (
    "你是一个起名大师，请模仿示例起3个具有{country}特色的名字。"
    "示例：男孩常用名{boy}，女孩常用名{girl}。"
    "请返回以逗号分隔的列表形式，仅返回名字列表，不要其他内容。"
)

MOCK_NAMES_BY_COUNTRY: dict[str, list[str]] = {
    "中国": ["小星星", "阳光宝", "快乐兔"],
    "美国": ["Sammy", "Lucy", "Charlie"],
    "日本": ["樱子", "太郎", "美咲"],
}


class NamingMasterService:
    """Run the 起名大师 chain with optional mock LLM."""

    def __init__(self) -> None:
        self._parser = CommaSeparatedListOutputParser()
        self._prompt = PromptTemplate.from_template(NAMING_PROMPT_TEMPLATE)

    async def run(
        self,
        country: str,
        boy_example: str,
        girl_example: str,
    ) -> NamingMasterResult:
        """Execute naming chain and return structured result with trace."""
        combined_input = f"{country} {boy_example} {girl_example}"
        is_safe, reason = check_input_safe(combined_input)
        if not is_safe:
            raise ValueError(reason)

        trace: list[ChainTraceStep] = []
        start = time.perf_counter()

        formatted = self._prompt.format(
            country=country, boy=boy_example, girl=girl_example
        )
        trace.append(
            ChainTraceStep(
                step="prompt",
                label="提示词模板 PromptTemplate",
                input_data=f"country={country}, boy={boy_example}, girl={girl_example}",
                output_data=formatted,
                duration_ms=int((time.perf_counter() - start) * 1000),
            )
        )

        used_mock = settings.use_mock_llm
        llm_start = time.perf_counter()
        token_usage: int | None = None
        llm_provider: str | None = None
        if used_mock:
            raw_output = ", ".join(
                MOCK_NAMES_BY_COUNTRY.get(country, ["小明", "小红", "小华"])
            )
        else:
            chat_result = await invoke_chat_with_fallback(
                [
                    ("system", KID_SYSTEM_PROMPT),
                    ("human", formatted),
                ]
            )
            raw_output = chat_result.content
            llm_provider = chat_result.provider_label
            token_usage = extract_token_usage(chat_result.response)

        trace.append(
            ChainTraceStep(
                step="llm",
                label="大语言模型 LLM"
                + (
                    " (演示模式)"
                    if used_mock
                    else f" ({llm_provider})"
                ),
                input_data=formatted,
                output_data=raw_output,
                duration_ms=int((time.perf_counter() - llm_start) * 1000),
                token_usage=token_usage,
            )
        )

        parse_start = time.perf_counter()
        names = self._parser.parse(sanitize_for_kids(raw_output))
        trace.append(
            ChainTraceStep(
                step="parser",
                label="输出解析器 OutputParser",
                input_data=raw_output,
                output_data=str(names),
                duration_ms=int((time.perf_counter() - parse_start) * 1000),
            )
        )

        return NamingMasterResult(
            names=names,
            formatted_prompt=formatted,
            raw_llm_output=raw_output,
            trace=trace,
            used_mock=used_mock,
            llm_provider=llm_provider,
        )
