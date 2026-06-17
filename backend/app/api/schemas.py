"""API request/response schemas."""

from typing import Literal

from pydantic import BaseModel, Field


class ChainTraceStepDTO(BaseModel):
    """Chain visualization step."""

    step: str
    label: str
    input_data: str
    output_data: str
    duration_ms: int = 0
    token_usage: int | None = None
    explanation: str = ""


class LessonExerciseDTO(BaseModel):
    """Exercise summary."""

    id: str
    title: str
    description: str
    game_type: str | None = None
    code_snippet_ids: list[str] = Field(default_factory=list)


class CodeSnippetDTO(BaseModel):
    """Reference code snippet for coder track."""

    id: str
    title: str
    chapter: str
    lesson_id: str
    source_file: str
    language: str
    code: str
    explanation: str
    doc_links: list[dict[str, str]] = Field(default_factory=list)


class LessonDTO(BaseModel):
    """Lesson list item."""

    id: str
    course_id: str
    module: str
    title: str
    summary: str
    order_index: int
    exercises: list[LessonExerciseDTO] = Field(default_factory=list)
    code_snippets: list[CodeSnippetDTO] = Field(default_factory=list)


class NamingMasterRequest(BaseModel):
    """Naming master chain input."""

    country: str = "中国"
    boy_example: str = "狗蛋"
    girl_example: str = "翠花"


class NamingMasterResponse(BaseModel):
    """Naming master chain output."""

    names: list[str]
    formatted_prompt: str
    raw_llm_output: str
    trace: list[ChainTraceStepDTO]
    used_mock: bool
    llm_provider: str | None = None


class ParserFixItRequest(BaseModel):
    """Parser fix-it input."""

    raw_output: str = Field(min_length=1, max_length=2000)


class ParserFixItResponse(BaseModel):
    """Parser fix-it output."""

    names: list[str]
    raw_output: str
    normalized_text: str
    strategy: str
    trace: list[ChainTraceStepDTO]


class LlmEventsRunRequest(BaseModel):
    """LangChain runtime events demo input."""

    mode: Literal["invoke", "stream", "batch", "astream_events", "structured"]
    question: str = Field(default="langchain是什么?", min_length=1, max_length=500)
    questions: list[str] | None = Field(default=None, max_length=5)


class LlmEventRecordDTO(BaseModel):
    """One standardized LangChain runtime event."""

    event: str
    name: str
    data: dict[str, object] = Field(default_factory=dict)


class LlmEventsRunResponse(BaseModel):
    """LangChain runtime events demo output."""

    mode: str
    used_mock: bool
    llm_provider: str | None = None
    answer: str | None = None
    chunks: list[str] | None = None
    answers: list[str] | None = None
    events: list[LlmEventRecordDTO] | None = None
    structured_output: dict[str, object] | None = None
    trace: list[ChainTraceStepDTO] = Field(default_factory=list)


class SemanticSearchRequest(BaseModel):
    """Semantic search lab input."""

    query: str = Field(min_length=1, max_length=500)
    mode: Literal["semantic", "keyword", "both"] = "both"


class RagQueryRequest(BaseModel):
    """RAG query input."""

    question: str = Field(min_length=1, max_length=500)


class RetrievalEvidenceDTO(BaseModel):
    """Retrieved chunk evidence."""

    chunk_id: str
    content: str
    score: float
    document_title: str


class SemanticSearchResponse(BaseModel):
    """Semantic search lab output."""

    query: str
    semantic_results: list[RetrievalEvidenceDTO]
    keyword_results: list[RetrievalEvidenceDTO]
    used_mock_embeddings: bool
    trace: list[ChainTraceStepDTO] = Field(default_factory=list)


class RagQueryResponse(BaseModel):
    """RAG query output."""

    answer: str
    question: str
    evidence: list[RetrievalEvidenceDTO]
    trace: list[ChainTraceStepDTO]
    used_mock: bool
    llm_provider: str | None = None
    used_mock_embeddings: bool = False


class ToolCallDTO(BaseModel):
    """One tool invocation from RAG Agent."""

    name: str
    input: str
    output: str


class RagAgentChatRequest(BaseModel):
    """RAG Agent chat input."""

    message: str = Field(min_length=1, max_length=500)


class RagAgentChatResponse(BaseModel):
    """RAG Agent chat output with tool-call trace."""

    answer: str
    message: str
    tool_calls: list[ToolCallDTO] = Field(default_factory=list)
    trace: list[ChainTraceStepDTO] = Field(default_factory=list)
    used_mock: bool
    llm_provider: str | None = None


class SubmitAttemptRequest(BaseModel):
    """Submit exercise attempt."""

    student_id: str
    lesson_id: str
    exercise_id: str
    score: float = Field(ge=0, le=100)
    is_correct: bool
    response_payload: dict[str, object] = Field(default_factory=dict)
    time_spent_seconds: int = Field(default=0, ge=0)


class ProgressRecordDTO(BaseModel):
    """Progress record response."""

    id: str
    student_id: str
    lesson_id: str
    completed: bool
    best_score: float
    attempts_count: int
    time_spent_seconds: int


class TeacherDashboardDTO(BaseModel):
    """Teacher dashboard aggregate."""

    tenant_id: str
    total_students: int
    completed_lessons: int
    average_score: float
    records: list[ProgressRecordDTO]
