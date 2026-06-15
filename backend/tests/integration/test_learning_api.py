"""Integration tests for learning API."""

import pytest


@pytest.mark.integration
@pytest.mark.asyncio
async def test_submit_attempt_when_valid_updates_progress(client) -> None:
    """POST attempt creates progress record."""
    response = await client.post(
        "/api/v1/learning/attempts",
        json={
            "student_id": "student-001",
            "lesson_id": "lesson-naming-master",
            "exercise_id": "ex-naming-master",
            "score": 85.0,
            "is_correct": True,
            "time_spent_seconds": 120,
        },
        headers={"X-Tenant-Id": "tenant-test"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["completed"] is True
    assert data["best_score"] == 85.0


@pytest.mark.integration
@pytest.mark.asyncio
async def test_teacher_dashboard_when_records_exist_returns_aggregate(client) -> None:
    """Teacher dashboard returns metrics."""
    await client.post(
        "/api/v1/learning/attempts",
        json={
            "student_id": "student-002",
            "lesson_id": "lesson-intro-rag",
            "exercise_id": "ex-rag-playground",
            "score": 90.0,
            "is_correct": True,
        },
        headers={"X-Tenant-Id": "tenant-test"},
    )
    response = await client.get(
        "/api/v1/learning/teacher/dashboard",
        headers={"X-Tenant-Id": "tenant-test", "X-User-Role": "teacher"},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["total_students"] >= 1
    assert data["average_score"] > 0


@pytest.mark.integration
@pytest.mark.tenant_isolation
@pytest.mark.asyncio
async def test_progress_tenant_a_cannot_see_tenant_b_data(client) -> None:
    """Progress records are isolated by tenant."""
    await client.post(
        "/api/v1/learning/attempts",
        json={
            "student_id": "student-a",
            "lesson_id": "lesson-llm-basics",
            "exercise_id": "ex-prompt-detective",
            "score": 100.0,
            "is_correct": True,
        },
        headers={"X-Tenant-Id": "tenant-a"},
    )
    response = await client.get(
        "/api/v1/learning/teacher/dashboard",
        headers={"X-Tenant-Id": "tenant-b", "X-User-Role": "teacher"},
    )
    assert response.status_code == 200
    records = response.json()["records"]
    assert all(r["student_id"] != "student-a" for r in records)
