"""Identity domain entities."""

from dataclasses import dataclass

from app.domain.shared import TenantScopedEntity, UserRole


@dataclass(kw_only=True)
class User(TenantScopedEntity):
    """Platform user."""

    email: str
    display_name: str
    role: UserRole


@dataclass(kw_only=True)
class StudentProfile(TenantScopedEntity):
    """Extended profile for student learners."""

    user_id: str
    grade_level: int
    avatar_emoji: str = "🧒"
