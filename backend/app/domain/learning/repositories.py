"""Repository interfaces for learning context."""

from abc import ABC, abstractmethod

from app.domain.learning.entities import Attempt, GameSession, ProgressRecord


class AttemptRepository(ABC):
    """Persistence port for attempts."""

    @abstractmethod
    async def save(self, attempt: Attempt) -> Attempt:
        """Persist an attempt."""

    @abstractmethod
    async def list_by_student(
        self, tenant_id: str, student_id: str
    ) -> list[Attempt]:
        """List attempts for a student within tenant."""


class ProgressRepository(ABC):
    """Persistence port for progress records."""

    @abstractmethod
    async def upsert(self, record: ProgressRecord) -> ProgressRecord:
        """Create or update progress."""

    @abstractmethod
    async def list_by_tenant(self, tenant_id: str) -> list[ProgressRecord]:
        """List all progress for tenant (teacher dashboard)."""

    @abstractmethod
    async def get_by_student_lesson(
        self, tenant_id: str, student_id: str, lesson_id: str
    ) -> ProgressRecord | None:
        """Fetch progress for one lesson."""


class GameSessionRepository(ABC):
    """Persistence port for game sessions."""

    @abstractmethod
    async def save(self, session: GameSession) -> GameSession:
        """Persist game session."""
