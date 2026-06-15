"""Learning progress API routes."""

from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import (
    get_db_session,
    get_progress_service,
    get_tenant_id,
    require_teacher_role,
)
from app.api.schemas import ProgressRecordDTO, SubmitAttemptRequest, TeacherDashboardDTO
from app.application.progress_service import ProgressService

router = APIRouter(prefix="/learning", tags=["learning"])


@router.post("/attempts", response_model=ProgressRecordDTO)
async def submit_attempt(
    body: SubmitAttemptRequest,
    tenant_id: str = Depends(get_tenant_id),
    session: AsyncSession = Depends(get_db_session),
) -> ProgressRecordDTO:
    """Submit exercise attempt and update progress."""
    service = get_progress_service(session)
    _, record = await service.submit_attempt(
        tenant_id=tenant_id,
        student_id=body.student_id,
        lesson_id=body.lesson_id,
        exercise_id=body.exercise_id,
        score=body.score,
        is_correct=body.is_correct,
        response_payload=body.response_payload,
        time_spent_seconds=body.time_spent_seconds,
    )
    return _to_dto(record)


@router.get("/progress/{student_id}", response_model=list[ProgressRecordDTO])
async def get_progress(
    student_id: str,
    tenant_id: str = Depends(get_tenant_id),
    session: AsyncSession = Depends(get_db_session),
) -> list[ProgressRecordDTO]:
    """Get progress for a student."""
    service = get_progress_service(session)
    records = await service.get_student_progress(tenant_id, student_id)
    return [_to_dto(r) for r in records]


@router.get("/teacher/dashboard", response_model=TeacherDashboardDTO)
async def teacher_dashboard(
    tenant_id: str = Depends(get_tenant_id),
    _role: str = Depends(require_teacher_role),
    session: AsyncSession = Depends(get_db_session),
) -> TeacherDashboardDTO:
    """Teacher dashboard with aggregate metrics."""
    service: ProgressService = get_progress_service(session)
    records = await service.get_teacher_dashboard(tenant_id)
    student_ids = {r.student_id for r in records}
    completed = sum(1 for r in records if r.completed)
    avg_score = (
        sum(r.best_score for r in records) / len(records) if records else 0.0
    )
    return TeacherDashboardDTO(
        tenant_id=tenant_id,
        total_students=len(student_ids),
        completed_lessons=completed,
        average_score=round(avg_score, 2),
        records=[_to_dto(r) for r in records],
    )


def _to_dto(record: object) -> ProgressRecordDTO:
    """Map progress record to DTO."""
    from app.domain.learning.entities import ProgressRecord

    assert isinstance(record, ProgressRecord)
    return ProgressRecordDTO(
        id=record.id,
        student_id=record.student_id,
        lesson_id=record.lesson_id,
        completed=record.completed,
        best_score=record.best_score,
        attempts_count=record.attempts_count,
        time_spent_seconds=record.time_spent_seconds,
    )
