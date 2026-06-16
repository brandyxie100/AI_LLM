"""API v1 router aggregation."""

from fastapi import APIRouter

from app.api.v1 import ai_tutor, learning, lessons

api_router = APIRouter(prefix="/api/v1")
api_router.include_router(lessons.router)
api_router.include_router(lessons.code_router)
api_router.include_router(ai_tutor.router)
api_router.include_router(learning.router)
