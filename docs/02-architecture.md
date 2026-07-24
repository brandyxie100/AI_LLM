# System Architecture — Teen AI Lab SaaS

## Layered Design (DDD)

```
frontend/          Next.js — student UI, teacher dashboard, chain visualizer
backend/app/
  api/             FastAPI routers, DTOs, auth deps
  application/     Use cases (lesson run, RAG query, progress save)
  domain/          Entities, value objects, repository interfaces
  infrastructure/  SQLAlchemy repos, LangChain adapters, vector store
```

**Dependency rule:** Domain has no outward dependencies.

## Product framing

English-first SaaS for middle school teens (~11–14).  
**Course A (L1–L7)** is implemented. **Course B (L8–L13)** is documented only — see [06-teen-curriculum-roadmap.md](./06-teen-curriculum-roadmap.md).

## API Surface (Course A — MVP)

| Prefix | Purpose |
|--------|---------|
| `GET /api/v1/lessons` | List lessons by course |
| `GET /api/v1/lessons/{id}` | Lesson detail + exercises |
| `POST /api/v1/ai/naming-master` | Run Naming Master chain with trace |
| `POST /api/v1/ai/rag/query` | RAG query with evidence |
| `POST /api/v1/ai/semantic-search` | Keyword vs semantic search (Lesson 6) |
| `POST /api/v1/ai/rag-agent/chat` | RAG Agent chat + tool-call trace (Lesson 7) |
| `POST /api/v1/learning/attempts` | Submit exercise attempt |
| `GET /api/v1/learning/progress` | Student progress |
| `GET /api/v1/teacher/dashboard` | Teacher aggregate view |

## Planned API surfaces (Course B — not implemented)

Sketch only; do not treat as stable contracts.

| Prefix (proposed) | Lesson | Purpose |
|-------------------|--------|---------|
| `POST /api/v1/ai/deep-agent/run` | L8 | Deep Agent multi-step run + plan/subagent trace |
| `POST /api/v1/ai/sql-agent/query` | L9 | NL → SQL preview; HITL approve for writes |
| `POST /api/v1/ai/multi-agent/run` | L10 | Multi-agent handoff trace |
| `POST /api/v1/ai/graph/run` | L12 | LangGraph invoke with checkpoint / interrupt |
| Observability | L13 | Optional LangSmith project env; no dedicated app API required |

## LangChain Flow — Naming Master (Lesson 2)

```mermaid
flowchart LR
  input[StudentInput] --> prompt[PromptTemplate]
  prompt --> llm[ChatOpenAI_or_Mock]
  llm --> parser[CommaSeparatedListParser]
  parser --> result[StructuredNames]
  prompt --> trace[ChainTrace]
  llm --> trace
  parser --> trace
```

## RAG Pipeline (Lesson 3)

```mermaid
flowchart LR
  docs[KnowledgeDocs] --> split[TextSplitter]
  split --> embed[Embeddings]
  embed --> store[VectorStore]
  query[StudentQuestion] --> retrieve[SimilaritySearch]
  store --> retrieve
  retrieve --> context[EvidenceChunks]
  context --> llm[LLM_with_Context]
  llm --> answer[GroundedAnswer]
```

## RAG Agent Pipeline (Lesson 7)

Fixed RAG (L3) always retrieves; the agent (L7) **decides** whether to call the search tool.

```mermaid
flowchart LR
  msg[StudentMessage] --> agent[create_agent]
  agent --> decide{Need search?}
  decide -->|no| direct[DirectAnswer]
  decide -->|yes| tool[search_knowledge_base]
  tool --> sem[SemanticSearchService]
  sem --> evidence[EvidenceChunks]
  evidence --> agent
  agent --> answer[GroundedOrDirectAnswer]
  tool --> trace[ToolCallTrace]
  agent --> trace
```

Reuses `SemanticSearchService` and `SHARED_KNOWLEDGE_CORPUS` from Lessons 3 and 6.  
Implementation: [04-lesson7-rag-agent-roadmap.md](./04-lesson7-rag-agent-roadmap.md).

## Course B foreshadow — LangGraph custom agent (L12)

```mermaid
flowchart LR
  msg2[StudentMessage] --> graph[StateGraph]
  graph --> nodeRetrieve{Retrieve?}
  nodeRetrieve -->|yes| retriever[RetrieverNode]
  nodeRetrieve -->|no| respond[RespondNode]
  retriever --> respond
  respond --> interrupt{HITL?}
  interrupt -->|approve| endNode[End]
  interrupt -->|edit| graph
```

LangSmith (L13) observes these runs externally via tracing env vars — see [07-langsmith-in-projects.md](./07-langsmith-in-projects.md).

## Data Model (Core)

- `Tenant`, `User`, `StudentProfile`
- `Course`, `Lesson`, `Exercise`
- `KnowledgeDocument`, `RagChunk`
- `Attempt`, `ProgressRecord`, `GameSession`

## Safety

- System prompt enforces teen-appropriate tone (English-first product goal).
- Pre-flight check on user input for banned topics.
- Post-flight check on LLM output before returning to client.
- Course B: sandboxed SQL DB + HITL for writes ([06-teen-curriculum-roadmap.md](./06-teen-curriculum-roadmap.md)).

## Local Development

```bash
make install
make dev          # backend :8000 + frontend :3000
make test
make lint
```

See `docs/03-operations.md` for deployment.
