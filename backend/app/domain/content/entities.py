"""Content domain entities."""

from dataclasses import dataclass, field

from app.domain.shared import GameType, LessonModule, TenantScopedEntity


@dataclass
class Exercise:
    """Single exercise within a lesson."""

    id: str
    title: str
    description: str
    game_type: GameType | None = None
    config: dict[str, object] = field(default_factory=dict)


@dataclass
class Lesson:
    """Lesson unit with exercises."""

    id: str
    course_id: str
    module: LessonModule
    title: str
    summary: str
    order_index: int
    exercises: list[Exercise] = field(default_factory=list)


@dataclass
class Course:
    """Top-level course container."""

    id: str
    tenant_id: str
    title: str
    description: str
    lessons: list[Lesson] = field(default_factory=list)


@dataclass(kw_only=True)
class KnowledgeDocument(TenantScopedEntity):
    """Source document for RAG."""

    title: str
    content: str
    lesson_id: str


@dataclass
class RagChunk:
    """Text chunk with embedding metadata."""

    id: str
    document_id: str
    tenant_id: str
    content: str
    embedding: list[float] = field(default_factory=list)
