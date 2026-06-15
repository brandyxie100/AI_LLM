"""SQLAlchemy repository implementations."""

import json

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.domain.learning.entities import Attempt, GameSession, ProgressRecord
from app.domain.learning.repositories import (
    AttemptRepository,
    GameSessionRepository,
    ProgressRepository,
)
from app.infrastructure.db.models import AttemptModel, GameSessionModel, ProgressModel


class SqlAlchemyAttemptRepository(AttemptRepository):
    """Attempt repository with tenant isolation."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, attempt: Attempt) -> Attempt:
        """Persist an attempt."""
        model = AttemptModel(
            id=attempt.id,
            tenant_id=attempt.tenant_id,
            student_id=attempt.student_id,
            lesson_id=attempt.lesson_id,
            exercise_id=attempt.exercise_id,
            score=attempt.score,
            is_correct=attempt.is_correct,
            response_json=json.dumps(attempt.response_payload),
            created_at=attempt.created_at,
        )
        self._session.add(model)
        await self._session.commit()
        return attempt

    async def list_by_student(
        self, tenant_id: str, student_id: str
    ) -> list[Attempt]:
        """List attempts filtered by tenant and student."""
        stmt = select(AttemptModel).where(
            AttemptModel.tenant_id == tenant_id,
            AttemptModel.student_id == student_id,
        )
        result = await self._session.execute(stmt)
        rows = result.scalars().all()
        return [
            Attempt(
                id=r.id,
                tenant_id=r.tenant_id,
                student_id=r.student_id,
                lesson_id=r.lesson_id,
                exercise_id=r.exercise_id,
                score=r.score,
                is_correct=r.is_correct,
                response_payload=json.loads(r.response_json),
                created_at=r.created_at,
            )
            for r in rows
        ]


class SqlAlchemyProgressRepository(ProgressRepository):
    """Progress repository with tenant isolation."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def upsert(self, record: ProgressRecord) -> ProgressRecord:
        """Create or update progress record."""
        stmt = select(ProgressModel).where(
            ProgressModel.tenant_id == record.tenant_id,
            ProgressModel.student_id == record.student_id,
            ProgressModel.lesson_id == record.lesson_id,
        )
        result = await self._session.execute(stmt)
        existing = result.scalar_one_or_none()
        if existing:
            existing.completed = record.completed
            existing.best_score = max(existing.best_score, record.best_score)
            existing.attempts_count = record.attempts_count
            existing.time_spent_seconds = record.time_spent_seconds
        else:
            self._session.add(
                ProgressModel(
                    id=record.id,
                    tenant_id=record.tenant_id,
                    student_id=record.student_id,
                    lesson_id=record.lesson_id,
                    completed=record.completed,
                    best_score=record.best_score,
                    attempts_count=record.attempts_count,
                    time_spent_seconds=record.time_spent_seconds,
                    created_at=record.created_at,
                )
            )
        await self._session.commit()
        return record

    async def list_by_tenant(self, tenant_id: str) -> list[ProgressRecord]:
        """List progress for tenant."""
        stmt = select(ProgressModel).where(ProgressModel.tenant_id == tenant_id)
        result = await self._session.execute(stmt)
        return [
            ProgressRecord(
                id=r.id,
                tenant_id=r.tenant_id,
                student_id=r.student_id,
                lesson_id=r.lesson_id,
                completed=r.completed,
                best_score=r.best_score,
                attempts_count=r.attempts_count,
                time_spent_seconds=r.time_spent_seconds,
                created_at=r.created_at,
            )
            for r in result.scalars().all()
        ]

    async def get_by_student_lesson(
        self, tenant_id: str, student_id: str, lesson_id: str
    ) -> ProgressRecord | None:
        """Fetch single progress record."""
        stmt = select(ProgressModel).where(
            ProgressModel.tenant_id == tenant_id,
            ProgressModel.student_id == student_id,
            ProgressModel.lesson_id == lesson_id,
        )
        result = await self._session.execute(stmt)
        r = result.scalar_one_or_none()
        if r is None:
            return None
        return ProgressRecord(
            id=r.id,
            tenant_id=r.tenant_id,
            student_id=r.student_id,
            lesson_id=r.lesson_id,
            completed=r.completed,
            best_score=r.best_score,
            attempts_count=r.attempts_count,
            time_spent_seconds=r.time_spent_seconds,
            created_at=r.created_at,
        )


class SqlAlchemyGameSessionRepository(GameSessionRepository):
    """Game session repository."""

    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def save(self, session: GameSession) -> GameSession:
        """Persist game session."""
        self._session.add(
            GameSessionModel(
                id=session.id,
                tenant_id=session.tenant_id,
                student_id=session.student_id,
                game_type=session.game_type,
                lesson_id=session.lesson_id,
                score=session.score,
                metadata_json=json.dumps(session.metadata),
                created_at=session.created_at,
            )
        )
        await self._session.commit()
        return session
