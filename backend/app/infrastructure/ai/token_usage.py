"""Extract token usage from LangChain response metadata."""

from typing import Any


def extract_token_usage(response: Any) -> int | None:
    """Return total tokens from LangChain AIMessage metadata if present."""
    metadata = getattr(response, "response_metadata", None)
    if not isinstance(metadata, dict):
        return None
    usage = metadata.get("token_usage") or metadata.get("usage")
    if not isinstance(usage, dict):
        return None
    total = usage.get("total_tokens")
    if isinstance(total, int):
        return total
    prompt = usage.get("prompt_tokens", 0)
    completion = usage.get("completion_tokens", 0)
    if isinstance(prompt, int) and isinstance(completion, int):
        combined = prompt + completion
        return combined if combined > 0 else None
    return None
