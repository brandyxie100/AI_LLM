"""AI tutor API routes."""

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import (
    get_llm_events_service,
    get_naming_service,
    get_parser_fixit_service,
    get_rag_agent_service,
    get_rag_service,
    get_semantic_search_service,
    get_tenant_id,
)
from app.api.schemas import (
    ChainTraceStepDTO,
    LlmEventRecordDTO,
    LlmEventsRunRequest,
    LlmEventsRunResponse,
    NamingMasterRequest,
    NamingMasterResponse,
    ParserFixItRequest,
    ParserFixItResponse,
    RagAgentChatRequest,
    RagAgentChatResponse,
    RagQueryRequest,
    RagQueryResponse,
    RetrievalEvidenceDTO,
    SemanticSearchRequest,
    SemanticSearchResponse,
    ToolCallDTO,
)
from app.domain.ai_tutor.value_objects import RetrievalEvidence
from app.infrastructure.ai.llm_events import LlmEventsService
from app.infrastructure.ai.naming_master import NamingMasterService
from app.infrastructure.ai.parser_fixit import ParserFixItService
from app.infrastructure.ai.rag_agent_service import RagAgentService
from app.infrastructure.ai.rag_service import RagService
from app.infrastructure.ai.semantic_search import SemanticSearchService

router = APIRouter(prefix="/ai", tags=["ai"])


@router.post("/naming-master", response_model=NamingMasterResponse)
async def run_naming_master(
    body: NamingMasterRequest,
    tenant_id: str = Depends(get_tenant_id),
    service: NamingMasterService = Depends(get_naming_service),
) -> NamingMasterResponse:
    """Run 起名大师 LangChain chain with visualization trace."""
    _ = tenant_id
    try:
        result = await service.run(
            country=body.country,
            boy_example=body.boy_example,
            girl_example=body.girl_example,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return NamingMasterResponse(
        names=result.names,
        formatted_prompt=result.formatted_prompt,
        raw_llm_output=result.raw_llm_output,
        trace=[ChainTraceStepDTO(**step.__dict__) for step in result.trace],
        used_mock=result.used_mock,
        llm_provider=result.llm_provider,
    )


@router.post("/parser/fix", response_model=ParserFixItResponse)
async def run_parser_fixit(
    body: ParserFixItRequest,
    tenant_id: str = Depends(get_tenant_id),
    service: ParserFixItService = Depends(get_parser_fixit_service),
) -> ParserFixItResponse:
    """Parse messy LLM output into a clean comma-separated name list."""
    _ = tenant_id
    try:
        result = await service.parse(body.raw_output)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return ParserFixItResponse(
        names=result.names,
        raw_output=result.raw_output,
        normalized_text=result.normalized_text,
        strategy=result.strategy,
        trace=[ChainTraceStepDTO(**step.__dict__) for step in result.trace],
    )


@router.post("/events/run", response_model=LlmEventsRunResponse)
async def run_llm_events(
    body: LlmEventsRunRequest,
    tenant_id: str = Depends(get_tenant_id),
    service: LlmEventsService = Depends(get_llm_events_service),
) -> LlmEventsRunResponse:
    """Demonstrate LangChain invoke/stream/batch/astream_events/structured output."""
    _ = tenant_id
    try:
        result = await service.run(
            mode=body.mode,
            question=body.question,
            questions=body.questions,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    events_dto = None
    if result.events is not None:
        events_dto = [
            LlmEventRecordDTO(event=e.event, name=e.name, data=e.data)
            for e in result.events
        ]

    return LlmEventsRunResponse(
        mode=result.mode,
        used_mock=result.used_mock,
        llm_provider=result.llm_provider,
        answer=result.answer,
        chunks=result.chunks,
        answers=result.answers,
        events=events_dto,
        structured_output=result.structured_output,
        trace=[ChainTraceStepDTO(**step.__dict__) for step in result.trace],
    )


@router.post("/semantic-search", response_model=SemanticSearchResponse)
async def run_semantic_search(
    body: SemanticSearchRequest,
    tenant_id: str = Depends(get_tenant_id),
    service: SemanticSearchService = Depends(get_semantic_search_service),
) -> SemanticSearchResponse:
    """Compare keyword vs semantic (embedding) search over kid-safe corpus."""
    try:
        result = await service.search(
            tenant_id=tenant_id,
            query=body.query,
            mode=body.mode,
        )
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    def _to_dto(items: list[RetrievalEvidence]) -> list[RetrievalEvidenceDTO]:
        return [
            RetrievalEvidenceDTO(
                chunk_id=e.chunk_id,
                content=e.content,
                score=e.score,
                document_title=e.document_title,
            )
            for e in items
        ]

    return SemanticSearchResponse(
        query=result.query,
        semantic_results=_to_dto(result.semantic_results),
        keyword_results=_to_dto(result.keyword_results),
        used_mock_embeddings=result.used_mock_embeddings,
        trace=[ChainTraceStepDTO(**step.__dict__) for step in result.trace],
    )


@router.post("/rag/query", response_model=RagQueryResponse)
async def rag_query(
    body: RagQueryRequest,
    tenant_id: str = Depends(get_tenant_id),
    service: RagService = Depends(get_rag_service),
) -> RagQueryResponse:
    """Run RAG query with retrieval evidence."""
    try:
        result = await service.query(tenant_id, body.question)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return RagQueryResponse(
        answer=result.answer,
        question=result.question,
        evidence=[
            RetrievalEvidenceDTO(
                chunk_id=e.chunk_id,
                content=e.content,
                score=e.score,
                document_title=e.document_title,
            )
            for e in result.evidence
        ],
        trace=[ChainTraceStepDTO(**step.__dict__) for step in result.trace],
        used_mock=result.used_mock,
        llm_provider=result.llm_provider,
        used_mock_embeddings=result.used_mock_embeddings,
    )


@router.post("/rag-agent/chat", response_model=RagAgentChatResponse)
async def rag_agent_chat(
    body: RagAgentChatRequest,
    tenant_id: str = Depends(get_tenant_id),
    service: RagAgentService = Depends(get_rag_agent_service),
) -> RagAgentChatResponse:
    """Chat with RAG Agent (tool calling + trace)."""
    try:
        result = await service.chat(tenant_id, body.message)
    except ValueError as exc:
        raise HTTPException(status_code=400, detail=str(exc)) from exc

    return RagAgentChatResponse(
        answer=result.answer,
        message=result.message,
        tool_calls=[
            ToolCallDTO(name=tc.name, input=tc.input, output=tc.output)
            for tc in result.tool_calls
        ],
        trace=[ChainTraceStepDTO(**step.__dict__) for step in result.trace],
        used_mock=result.used_mock,
        llm_provider=result.llm_provider,
    )
