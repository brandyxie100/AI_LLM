"""AI tutor API routes."""

from fastapi import APIRouter, Depends, HTTPException

from app.api.deps import get_naming_service, get_rag_service, get_tenant_id
from app.api.schemas import (
    ChainTraceStepDTO,
    NamingMasterRequest,
    NamingMasterResponse,
    RagQueryRequest,
    RagQueryResponse,
    RetrievalEvidenceDTO,
)
from app.infrastructure.ai.naming_master import NamingMasterService
from app.infrastructure.ai.rag_service import RagService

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
    )
