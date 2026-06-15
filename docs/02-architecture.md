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
