"""Tests for course code snippet registry and API."""

import pytest

from app.infrastructure.content.code_registry import (
    get_snippet,
    list_all_snippets,
    list_snippets_for_lesson,
)


def test_list_snippets_for_naming_master_lesson_returns_three() -> None:
    """Naming master lesson includes snippets 1.1–1.3."""
    snippets = list_snippets_for_lesson("lesson-naming-master")
    ids = {s.id for s in snippets}
    assert ids == {"1.1", "1.2", "1.3"}


def test_list_snippets_for_providers_lesson_returns_three() -> None:
    """Provider lesson includes OpenAI, DeepSeek, Anthropic snippets."""
    snippets = list_snippets_for_lesson("lesson-llm-providers")
    ids = {s.id for s in snippets}
    assert ids == {"2.1", "2.2", "2.3"}


def test_snippet_code_loads_from_course_code_file() -> None:
    """Snippet body is read from course_code directory."""
    snippet = get_snippet("1.1")
    assert snippet is not None
    assert "ChatOpenAI" in snippet.code
    assert "PromptTemplate" in snippet.code


def test_list_all_snippets_has_seven_entries() -> None:
    """Registry exposes all chapter 1 and 2 examples."""
    assert len(list_all_snippets()) == 7
