"""FastAPI dependencies."""

from collections.abc import AsyncGenerator

from fastapi import Header, HTTPException
from sqlalchemy.ext.asyncio import AsyncSession

from app.application.progress_service import ProgressService
from app.config import settings
from app.infrastructure.ai.llm_events import LlmEventsService
from app.infrastructure.ai.naming_master import NamingMasterService
from app.infrastructure.ai.parser_fixit import ParserFixItService
from app.infrastructure.ai.rag_agent_service import RagAgentService
from app.infrastructure.ai.rag_service import RagService
from app.infrastructure.ai.semantic_search import SemanticSearchService
from app.infrastructure.db.session import async_session_factory
from app.infrastructure.repositories.learning_repos import (
    SqlAlchemyAttemptRepository,
    SqlAlchemyProgressRepository,
)

_naming_service = NamingMasterService()
_parser_fixit_service = ParserFixItService()
_llm_events_service = LlmEventsService()
_semantic_search_service = SemanticSearchService()
_rag_service = RagService(semantic_search=_semantic_search_service)
_rag_agent_service = RagAgentService(semantic_search=_semantic_search_service)


async def get_db_session() -> AsyncGenerator[AsyncSession, None]:
    """Provide database session."""
    async with async_session_factory() as session:
        yield session


def get_tenant_id(x_tenant_id: str | None = Header(default=None)) -> str:
    """Resolve tenant from header or demo default."""
    return x_tenant_id or settings.demo_tenant_id


def get_progress_service(session: AsyncSession) -> ProgressService:
    """Build progress service with repositories."""
    return ProgressService(
        SqlAlchemyAttemptRepository(session),
        SqlAlchemyProgressRepository(session),
    )


def get_naming_service() -> NamingMasterService:
    """Return naming master service singleton."""
    return _naming_service


def get_parser_fixit_service() -> ParserFixItService:
    """Return parser fix-it service singleton."""
    return _parser_fixit_service


def get_llm_events_service() -> LlmEventsService:
    """Return LLM events demo service singleton."""
    return _llm_events_service


def get_semantic_search_service() -> SemanticSearchService:
    """Return semantic search service singleton."""
    return _semantic_search_service


def get_rag_service() -> RagService:
    """Return RAG service singleton."""
    return _rag_service


def get_rag_agent_service() -> RagAgentService:
    """Return RAG Agent service singleton."""
    return _rag_agent_service


def require_teacher_role(x_user_role: str | None = Header(default="teacher")) -> str:
    """Simple role check for teacher endpoints."""
    if x_user_role not in ("teacher", "admin"):
        raise HTTPException(status_code=403, detail="需要教师权限")
    return x_user_role
