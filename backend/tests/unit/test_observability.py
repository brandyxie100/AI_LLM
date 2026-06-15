"""Tests for observability middleware."""

import pytest
from httpx import ASGITransport, AsyncClient

from app.main import app


@pytest.mark.asyncio
async def test_health_includes_request_id_and_latency_headers() -> None:
    """Middleware adds X-Request-Id and X-Response-Time-Ms headers."""
    transport = ASGITransport(app=app)
    async with AsyncClient(transport=transport, base_url="http://test") as client:
        response = await client.get("/health", headers={"X-Request-Id": "test-req-1"})
    assert response.status_code == 200
    assert response.headers.get("X-Request-Id") == "test-req-1"
    assert response.headers.get("X-Response-Time-Ms") is not None
