"""Tests for parser fix-it service and messy output normalization."""

import pytest

from app.infrastructure.ai.parser_fixit import ParserFixItService
from app.infrastructure.ai.parsers import (
    CommaSeparatedListOutputParser,
    normalize_messy_llm_output,
    parse_messy_name_output,
)


def test_normalize_messy_llm_output_when_chinese_prefix_strips_label() -> None:
    """Normalizer removes common name prefixes before parsing."""
    raw = "名字：星星，月亮，太阳"
    assert normalize_messy_llm_output(raw) == "星星, 月亮, 太阳"


def test_parse_messy_name_output_when_narrative_extracts_names() -> None:
    """Narrative output extracts names via 叫XXX pattern."""
    raw = "有个小朋友叫小明, 他有个朋友叫小红, 还有个朋友叫小华"
    result = parse_messy_name_output(raw)
    assert result.strategy == "narrative"
    assert result.names == ["小明", "小红", "小华"]
    assert any(step.step == "extract" for step in result.steps)


def test_parse_messy_name_output_when_duplicates_dedupes() -> None:
    """Labeled list with duplicates runs dedupe step."""
    raw = "名字：星星，月亮，太阳，云朵，彩虹，星星，月亮，太阳，云朵，彩虹"
    result = parse_messy_name_output(raw)
    assert result.strategy == "labeled_list"
    assert result.names == ["星星", "月亮", "太阳", "云朵", "彩虹"]
    assert any(step.step == "dedupe" for step in result.steps)


def test_parse_comma_separated_list_when_messy_chinese_commas_returns_items() -> None:
    """Basic parser handles Chinese commas and prefixes."""
    parser = CommaSeparatedListOutputParser()
    result = parser.parse("名字：星星，月亮，太阳")
    assert result == ["星星", "月亮", "太阳"]


@pytest.mark.asyncio
async def test_parser_fixit_service_when_narrative_returns_five_step_trace() -> None:
    """Parser fix-it returns educational multi-step trace."""
    service = ParserFixItService()
    result = await service.parse("有个小朋友叫小明, 他有个朋友叫小红, 还有个朋友叫小华")
    assert result.names == ["小明", "小红", "小华"]
    assert result.strategy == "narrative"
    assert len(result.trace) >= 4
    assert result.trace[0].step == "detect"
    assert result.trace[0].explanation
