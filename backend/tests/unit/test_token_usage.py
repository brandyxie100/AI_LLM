"""Tests for token usage extraction."""

from types import SimpleNamespace

from app.infrastructure.ai.token_usage import extract_token_usage


def test_extract_token_usage_when_metadata_present_returns_total() -> None:
    """Extract total tokens from response metadata."""
    response = SimpleNamespace(
        response_metadata={"token_usage": {"total_tokens": 42}},
    )
    assert extract_token_usage(response) == 42


def test_extract_token_usage_when_missing_returns_none() -> None:
    """Return None when metadata is absent."""
    assert extract_token_usage(SimpleNamespace()) is None
