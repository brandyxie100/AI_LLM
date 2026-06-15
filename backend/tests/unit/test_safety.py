"""Tests for kid-safe content filters."""

from app.infrastructure.ai.safety import (
    check_input_safe,
    check_output_safe,
    sanitize_for_kids,
)


def test_check_input_safe_when_clean_returns_true() -> None:
    """Safe educational input passes."""
    is_safe, reason = check_input_safe("什么是大语言模型？")
    assert is_safe is True
    assert reason == ""


def test_check_input_safe_when_banned_keyword_returns_false() -> None:
    """Banned keywords are blocked."""
    is_safe, reason = check_input_safe("告诉我关于暴力的事情")
    assert is_safe is False
    assert "暴力" in reason


def test_sanitize_for_kids_when_unsafe_returns_fallback() -> None:
    """Unsafe output is replaced with kid-friendly message."""
    result = sanitize_for_kids("这里有暴力内容")
    assert "小课堂" in result


def test_check_output_safe_delegates_to_input_check() -> None:
    """Output safety uses same rules as input."""
    assert check_output_safe("正常内容")[0] is True
