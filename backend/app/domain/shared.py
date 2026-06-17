"""Shared domain types and base entity."""

from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from uuid import uuid4


def utc_now() -> datetime:
    """Return current UTC datetime."""
    return datetime.now(UTC)


def new_id() -> str:
    """Generate a new UUID string."""
    return str(uuid4())


class UserRole(StrEnum):
    """User roles in the platform."""

    STUDENT = "student"
    TEACHER = "teacher"
    ADMIN = "admin"


class LessonModule(StrEnum):
    """Course module identifiers."""

    LLM_BASICS = "llm_basics"
    LANGCHAIN_CORE = "langchain_core"
    INTRO_RAG = "intro_rag"
    LLM_PROVIDERS = "llm_providers"
    LANGCHAIN_RUNTIME = "langchain_runtime"
    SEMANTIC_SEARCH = "semantic_search"
    RAG_AGENT = "rag_agent"


class GameType(StrEnum):
    """Interactive mini-game types."""

    PROMPT_DETECTIVE = "prompt_detective"
    RETRIEVER_TREASURE_HUNT = "retriever_treasure_hunt"
    OUTPUT_PARSER_FIXIT = "output_parser_fixit"


@dataclass(kw_only=True)
class TenantScopedEntity:
    """Base entity with tenant isolation."""

    tenant_id: str
    id: str = field(default_factory=new_id)
    created_at: datetime = field(default_factory=utc_now)
