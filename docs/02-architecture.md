# System Architecture — Kid AI Education SaaS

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

## API Surface (MVP)

| Prefix | Purpose |
|--------|---------|
| `GET /api/v1/lessons` | List lessons by course |
| `GET /api/v1/lessons/{id}` | Lesson detail + exercises |
| `POST /api/v1/ai/naming-master` | Run 起名大师 chain with trace |
| `POST /api/v1/ai/rag/query` | RAG query with evidence |
| `POST /api/v1/ai/semantic-search` | Keyword vs semantic search (Lesson 6) |
| `POST /api/v1/ai/rag-agent/chat` | RAG Agent chat + tool-call trace *(Lesson 7)* |
| `POST /api/v1/learning/attempts` | Submit exercise attempt |
| `GET /api/v1/learning/progress` | Student progress |
| `GET /api/v1/teacher/dashboard` | Teacher aggregate view |

## LangChain Flow — 起名大师 2.0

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

## RAG Pipeline (MVP)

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
Implementation: [docs/04-lesson7-rag-agent-roadmap.md](docs/04-lesson7-rag-agent-roadmap.md).

## Data Model (Core)

- `Tenant`, `User`, `StudentProfile`
- `Course`, `Lesson`, `Exercise`
- `KnowledgeDocument`, `RagChunk`
- `Attempt`, `ProgressRecord`, `GameSession`

## Safety

- System prompt enforces kid-appropriate tone (Chinese).
- Pre-flight check on user input for banned topics.
- Post-flight check on LLM output before returning to client.

## Local Development

```bash
make install
make dev          # backend :8000 + frontend :3000
make test
make lint
```

See `docs/03-operations.md` for deployment.
