"""Billing bounded context placeholder for Phase 2."""

from dataclasses import dataclass

from app.domain.shared import TenantScopedEntity


@dataclass(kw_only=True)
class SubscriptionPlan(TenantScopedEntity):
    """Placeholder subscription plan entity (not wired in MVP)."""

    name: str
    price_cents: int
    is_active: bool = True


class BillingService:
    """Placeholder billing service — implement Stripe integration in Phase 2."""

    def is_billing_enabled(self) -> bool:
        """Return whether billing is active (always False in MVP)."""
        return False
