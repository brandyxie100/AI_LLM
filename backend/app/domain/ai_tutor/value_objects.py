"""AI tutor domain value objects."""

from dataclasses import dataclass, field


@dataclass
class ChainTraceStep:
    """One step in a LangChain visualization trace."""

    step: str
    label: str
    input_data: str
    output_data: str
    duration_ms: int = 0
    token_usage: int | None = None
    explanation: str = ""


@dataclass
class NamingMasterResult:
    """Structured output from naming master chain."""

    names: list[str]
    formatted_prompt: str
    raw_llm_output: str
    trace: list[ChainTraceStep] = field(default_factory=list)
    used_mock: bool = False
    llm_provider: str | None = None


@dataclass
class RetrievalEvidence:
    """One retrieved chunk with score."""

    chunk_id: str
    content: str
    score: float
    document_title: str


@dataclass
class RagQueryResult:
    """RAG query response with evidence."""

    answer: str
    question: str
    evidence: list[RetrievalEvidence] = field(default_factory=list)
    trace: list[ChainTraceStep] = field(default_factory=list)
    used_mock: bool = False
    llm_provider: str | None = None
    used_mock_embeddings: bool = False


@dataclass
class ToolCallRecord:
    """One tool invocation observed during agent run."""

    name: str
    input: str
    output: str


@dataclass
class RagAgentChatResult:
    """RAG Agent chat response with optional tool-call trace."""

    answer: str
    message: str
    tool_calls: list[ToolCallRecord] = field(default_factory=list)
    trace: list[ChainTraceStep] = field(default_factory=list)
    used_mock: bool = False
    llm_provider: str | None = None
