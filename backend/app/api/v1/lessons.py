"""Lesson API routes."""

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_tenant_id
from app.api.schemas import LessonDTO, LessonExerciseDTO
from app.infrastructure.content.catalog import get_lesson, list_lessons

router = APIRouter(prefix="/lessons", tags=["lessons"])


@router.get("", response_model=list[LessonDTO])
async def list_all_lessons(
    tenant_id: str = Depends(get_tenant_id),
) -> list[LessonDTO]:
    """List all lessons for the tenant."""
    lessons = list_lessons(tenant_id)
    return [_to_dto(lesson) for lesson in lessons]


@router.get("/{lesson_id}", response_model=LessonDTO)
async def get_lesson_detail(
    lesson_id: str,
    tenant_id: str = Depends(get_tenant_id),
) -> LessonDTO:
    """Get lesson detail with exercises."""
    lesson = get_lesson(tenant_id, lesson_id)
    if lesson is None:
        raise HTTPException(status_code=404, detail="课程未找到")
    return _to_dto(lesson)


def _to_dto(lesson: object) -> LessonDTO:
    """Map domain lesson to DTO."""
    from app.domain.content.entities import Lesson

    assert isinstance(lesson, Lesson)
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
            )
            for ex in lesson.exercises
        ],
    )
