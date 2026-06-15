"""Learning domain entities."""

from dataclasses import dataclass, field

from app.domain.shared import TenantScopedEntity, utc_now


@dataclass(kw_only=True)
class Attempt(TenantScopedEntity):
    """Student exercise attempt record."""

    student_id: str
    lesson_id: str
    exercise_id: str
    score: float
    is_correct: bool
    response_payload: dict[str, object] = field(default_factory=dict)
    completed_at: object = field(default_factory=utc_now)


@dataclass(kw_only=True)
class ProgressRecord(TenantScopedEntity):
    """Aggregated lesson progress for a student."""

    student_id: str
    lesson_id: str
    completed: bool = False
    best_score: float = 0.0
    attempts_count: int = 0
    time_spent_seconds: int = 0


@dataclass(kw_only=True)
class GameSession(TenantScopedEntity):
    """Mini-game session result."""

    student_id: str
    game_type: str
    lesson_id: str
    score: float
    metadata: dict[str, object] = field(default_factory=dict)
