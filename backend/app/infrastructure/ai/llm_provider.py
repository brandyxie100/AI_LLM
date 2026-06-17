"""Shared chat model invocation with multi-provider fallback."""

from __future__ import annotations

import logging
from dataclasses import dataclass
from typing import Any, cast

from langchain_core.language_models.chat_models import BaseChatModel
from langchain_core.messages import AIMessage, HumanMessage, SystemMessage

from app.config import settings

logger = logging.getLogger(__name__)

PROVIDER_LABELS = {
    "openai": "OpenAI",
    "deepseek": "DeepSeek",
    "anthropic": "Anthropic",
}


@dataclass
class ChatInvokeResult:
    """Result from a chat model invocation."""

    content: str
    provider: str
    provider_label: str
    response: Any


def _build_chat_model(provider: str) -> BaseChatModel:
    """Construct a LangChain chat model for the given provider."""
    if provider == "openai":
        from langchain_openai import ChatOpenAI

        return cast(
            BaseChatModel,
            ChatOpenAI(
                model=settings.openai_model,
                temperature=0,
                api_key=settings.openai_api_key,
                base_url=settings.openai_api_base,
            ),
        )
    if provider == "deepseek":
        from langchain_deepseek import ChatDeepSeek

        return cast(
            BaseChatModel,
            ChatDeepSeek(
                model_name=settings.deepseek_model,
                temperature=0,
                api_key=settings.deepseek_api_key,
                api_base=settings.deepseek_api_base,
            ),
        )
    if provider == "anthropic":
        from langchain_anthropic import ChatAnthropic

        return cast(
            BaseChatModel,
            ChatAnthropic(
                model=settings.anthropic_model,
                api_key=settings.anthropic_api_key,
                base_url=settings.anthropic_api_base_normalized,
            ),
        )
    raise ValueError(f"Unknown provider: {provider}")


def _to_langchain_messages(
    messages: list[tuple[str, str]],
) -> list[SystemMessage | HumanMessage]:
    """Convert (role, content) tuples to LangChain messages."""
    converted: list[SystemMessage | HumanMessage] = []
    for role, content in messages:
        if role == "system":
            converted.append(SystemMessage(content=content))
        else:
            converted.append(HumanMessage(content=content))
    return converted


async def invoke_chat_with_fallback(
    messages: list[tuple[str, str]],
) -> ChatInvokeResult:
    """Invoke chat model using first available provider, with fallback on failure."""
    providers = settings.configured_llm_providers
    if not providers:
        raise RuntimeError("No LLM API key configured")

    last_error: Exception | None = None
    for provider in providers:
        try:
            llm = _build_chat_model(provider)
            response = await llm.ainvoke(_to_langchain_messages(messages))
            if isinstance(response, AIMessage):
                content = response.content
            else:
                content = str(response)
            return ChatInvokeResult(
                content=str(content),
                provider=provider,
                provider_label=PROVIDER_LABELS.get(provider, provider),
                response=response,
            )
        except Exception as exc:  # noqa: BLE001 — try next provider
            logger.warning("LLM provider %s failed: %s", provider, exc)
            last_error = exc
            continue

    assert last_error is not None
    raise last_error


def build_primary_chat_model() -> tuple[BaseChatModel, str]:
    """Return chat model for the first configured provider."""
    providers = settings.configured_llm_providers
    if not providers:
        raise RuntimeError("No LLM API key configured")
    provider = providers[0]
    return _build_chat_model(provider), PROVIDER_LABELS.get(provider, provider)
