"""Seed demo progress data for teacher dashboard."""

import asyncio

from app.config import settings
from app.domain.learning.entities import ProgressRecord
from app.domain.shared import new_id
from app.infrastructure.db.session import async_session_factory, init_db
from app.infrastructure.repositories.learning_repos import SqlAlchemyProgressRepository

DEMO_RECORDS = [
    ("student-demo-1", "lesson-llm-basics", True, 95.0, 2, 300),
    ("student-demo-1", "lesson-naming-master", True, 88.0, 3, 420),
    ("student-demo-1", "lesson-intro-rag", False, 70.0, 1, 180),
    ("student-demo-2", "lesson-llm-basics", True, 100.0, 1, 240),
    ("student-demo-2", "lesson-naming-master", False, 60.0, 2, 360),
]


async def main() -> None:
    """Insert demo progress records."""
    await init_db()
    async with async_session_factory() as session:
        repo = SqlAlchemyProgressRepository(session)
        tenant_id = settings.demo_tenant_id
        for student_id, lesson_id, completed, score, attempts, time_spent in DEMO_RECORDS:
            await repo.upsert(
                ProgressRecord(
                    tenant_id=tenant_id,
                    id=new_id(),
                    student_id=student_id,
                    lesson_id=lesson_id,
                    completed=completed,
                    best_score=score,
                    attempts_count=attempts,
                    time_spent_seconds=time_spent,
                )
            )
    print(f"Seeded {len(DEMO_RECORDS)} demo progress records for tenant {settings.demo_tenant_id}")


if __name__ == "__main__":
    asyncio.run(main())
