"""Tests for billing placeholder."""

from app.domain.billing.placeholder import BillingService


def test_billing_service_is_disabled_in_mvp() -> None:
    """Billing remains off until Phase 2."""
    service = BillingService()
    assert service.is_billing_enabled() is False
