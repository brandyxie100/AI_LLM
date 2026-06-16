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


def test_list_snippets_for_events_lesson_returns_five() -> None:
    """Events lesson includes chapter 3 runtime snippets."""
    snippets = list_snippets_for_lesson("lesson-langchain-events")
    ids = {s.id for s in snippets}
    assert ids == {"3.0", "3.1", "3.2", "3.3", "3.4"}


def test_list_snippets_for_semantic_search_lesson_returns_four() -> None:
    """Semantic search lesson includes chapter 4 snippets."""
    snippets = list_snippets_for_lesson("lesson-semantic-search")
    ids = {s.id for s in snippets}
    assert ids == {"4.1", "4.2", "4.3", "4.4"}


def test_snippet_code_loads_from_course_code_file() -> None:
    """Snippet body is read from course_code directory."""
    snippet = get_snippet("1.1")
    assert snippet is not None
    assert "ChatOpenAI" in snippet.code
    assert "PromptTemplate" in snippet.code


def test_list_all_snippets_has_sixteen_entries() -> None:
    """Registry exposes chapter 1–4 examples."""
    assert len(list_all_snippets()) == 16
