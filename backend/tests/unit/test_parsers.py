"""Tests for comma-separated list parser."""

from app.infrastructure.ai.parsers import CommaSeparatedListOutputParser


def test_parse_comma_separated_list_when_valid_returns_items() -> None:
    """Parser splits comma-separated values."""
    parser = CommaSeparatedListOutputParser()
    result = parser.parse("小明, 小红, 小华")
    assert result == ["小明", "小红", "小华"]


def test_parse_comma_separated_list_when_empty_returns_empty() -> None:
    """Parser returns empty list for blank input."""
    parser = CommaSeparatedListOutputParser()
    assert parser.parse("") == []
    assert parser.parse("   ") == []
