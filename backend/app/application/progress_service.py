"""Application use cases for learning progress."""

from app.domain.learning.entities import Attempt, ProgressRecord
from app.domain.learning.repositories import AttemptRepository, ProgressRepository
from app.domain.shared import new_id


class ProgressService:
    """Orchestrate attempt recording and progress updates."""

    def __init__(
        self,
        attempt_repo: AttemptRepository,
        progress_repo: ProgressRepository,
    ) -> None:
        self._attempt_repo = attempt_repo
        self._progress_repo = progress_repo

    async def submit_attempt(
        self,
        tenant_id: str,
        student_id: str,
        lesson_id: str,
        exercise_id: str,
        score: float,
        is_correct: bool,
        response_payload: dict[str, object],
        time_spent_seconds: int = 0,
    ) -> tuple[Attempt, ProgressRecord]:
        """Save attempt and update progress aggregate."""
        attempt = Attempt(
            tenant_id=tenant_id,
            id=new_id(),
            student_id=student_id,
            lesson_id=lesson_id,
            exercise_id=exercise_id,
            score=score,
            is_correct=is_correct,
            response_payload=response_payload,
        )
        await self._attempt_repo.save(attempt)

        existing = await self._progress_repo.get_by_student_lesson(
            tenant_id, student_id, lesson_id
        )
        attempts_count = (existing.attempts_count if existing else 0) + 1
        best_score = max(score, existing.best_score if existing else 0.0)
        completed = is_correct or (existing.completed if existing else False)

        record = ProgressRecord(
            tenant_id=tenant_id,
            id=existing.id if existing else new_id(),
            student_id=student_id,
            lesson_id=lesson_id,
            completed=completed,
            best_score=best_score,
            attempts_count=attempts_count,
            time_spent_seconds=(
                (existing.time_spent_seconds if existing else 0) + time_spent_seconds
            ),
        )
        await self._progress_repo.upsert(record)
        return attempt, record

    async def get_student_progress(
        self, tenant_id: str, student_id: str
    ) -> list[ProgressRecord]:
        """List all progress for a student."""
        all_records = await self._progress_repo.list_by_tenant(tenant_id)
        return [r for r in all_records if r.student_id == student_id]

    async def get_teacher_dashboard(
        self, tenant_id: str
    ) -> list[ProgressRecord]:
        """Return all progress for teacher view."""
        return await self._progress_repo.list_by_tenant(tenant_id)
