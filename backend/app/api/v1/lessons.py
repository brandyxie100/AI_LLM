"""Lesson API routes."""

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_tenant_id
from app.api.schemas import CodeSnippetDTO, LessonDTO, LessonExerciseDTO
from app.infrastructure.content.catalog import get_lesson, list_lessons
from app.infrastructure.content.code_registry import (
    CodeSnippet,
    get_snippet,
    list_all_snippets,
    list_snippets_for_lesson,
)

router = APIRouter(prefix="/lessons", tags=["lessons"])


@router.get("", response_model=list[LessonDTO])
async def list_all_lessons(
    tenant_id: str = Depends(get_tenant_id),
) -> list[LessonDTO]:
    """List all lessons for the tenant."""
    lessons = list_lessons(tenant_id)
    return [_to_dto(lesson, include_code=False) for lesson in lessons]


@router.get("/{lesson_id}", response_model=LessonDTO)
async def get_lesson_detail(
    lesson_id: str,
    tenant_id: str = Depends(get_tenant_id),
) -> LessonDTO:
    """Get lesson detail with exercises and reference code."""
    lesson = get_lesson(tenant_id, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="课程未找到")
    return _to_dto(lesson, include_code=True)


@router.get("/{lesson_id}/code-snippets", response_model=list[CodeSnippetDTO])
async def get_lesson_code_snippets(
    lesson_id: str,
    tenant_id: str = Depends(get_tenant_id),
) -> list[CodeSnippetDTO]:
    """Get reference code snippets for a lesson."""
    _ = tenant_id
    if get_lesson(tenant_id, lesson_id) is None and not list_snippets_for_lesson(
        lesson_id
    ):
        raise HTTPException(status_code=404, detail="课程未找到")
    return [_snippet_to_dto(s) for s in list_snippets_for_lesson(lesson_id)]


code_router = APIRouter(prefix="/code-snippets", tags=["code"])


@code_router.get("", response_model=list[CodeSnippetDTO])
async def list_code_snippets() -> list[CodeSnippetDTO]:
    """List all course reference code snippets."""
    return [_snippet_to_dto(s) for s in list_all_snippets()]


@code_router.get("/{snippet_id}", response_model=CodeSnippetDTO)
async def get_code_snippet(snippet_id: str) -> CodeSnippetDTO:
    """Get one reference code snippet by id."""
    snippet = get_snippet(snippet_id)
    if snippet is None:
        raise HTTPException(status_code=404, detail="代码示例未找到")
    return _snippet_to_dto(snippet)


def _to_dto(lesson: object, *, include_code: bool) -> LessonDTO:
    """Map domain lesson to DTO."""
    from app.domain.content.entities import Lesson

    assert isinstance(lesson, Lesson)
    snippets = list_snippets_for_lesson(lesson.id) if include_code else []
    return LessonDTO(
        id=lesson.id,
        course_id=lesson.course_id,
        module=lesson.module.value,
        title=lesson.title,
        summary=lesson.summary,
        order_index=lesson.order_index,
        exercises=[
            LessonExerciseDTO(
                id=ex.id,
                title=ex.title,
                description=ex.description,
                game_type=ex.game_type.value if ex.game_type else None,
                code_snippet_ids=_extract_code_snippet_ids(ex.config),
            )
            for ex in lesson.exercises
        ],
        code_snippets=[_snippet_to_dto(s) for s in snippets],
    )


def _extract_code_snippet_ids(config: dict[str, object]) -> list[str]:
    """Extract code snippet ids from exercise config safely."""
    raw = config.get("code_snippet_ids", [])
    if not isinstance(raw, list):
        return []
    return [item for item in raw if isinstance(item, str)]


def _snippet_to_dto(snippet: CodeSnippet) -> CodeSnippetDTO:
    """Map registry snippet to API DTO."""
    return CodeSnippetDTO(
        id=snippet.id,
        title=snippet.title,
        chapter=snippet.chapter,
        lesson_id=snippet.lesson_id,
        source_file=snippet.source_file,
        language=snippet.language,
        code=snippet.code,
        explanation=snippet.explanation,
        doc_links=[{"title": t, "url": u} for t, u in snippet.doc_links],
    )
