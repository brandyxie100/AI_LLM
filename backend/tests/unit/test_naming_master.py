"""Tests for naming master LangChain service."""

import pytest

from app.infrastructure.ai.naming_master import NamingMasterService


@pytest.mark.asyncio
async def test_run_naming_master_when_valid_input_returns_names() -> None:
    """Naming master returns parsed name list in mock mode."""
    service = NamingMasterService()
    result = await service.run(country="中国", boy_example="狗蛋", girl_example="翠花")
    assert len(result.names) >= 1
    assert result.used_mock is True
    assert len(result.trace) == 3
    assert result.trace[0].step == "prompt"
    assert result.trace[1].step == "llm"
    assert result.trace[2].step == "parser"


@pytest.mark.asyncio
async def test_run_naming_master_when_unsafe_input_raises() -> None:
    """Unsafe input is rejected."""
    service = NamingMasterService()
    with pytest.raises(ValueError, match="不适合"):
        await service.run(country="暴力", boy_example="a", girl_example="b")
