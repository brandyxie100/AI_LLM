# MVP Scope — Kid AI Education SaaS

## Product Goal

A kid-friendly SaaS platform (primary school, Chinese-first) that teaches LLM fundamentals, LangChain concepts, and intro RAG through visual explainers and mini-games.

## In Scope (MVP)

| Area | Deliverable |
|------|-------------|
| **Module 1** | LLM basics — temperature, prompts, model role |
| **Module 2** | LangChain — PromptTemplate, output parser, chain (`起名大师 2.0`) |
| **Module 3** | Intro RAG — chunk → embed → retrieve → answer with evidence |
| **Module 4** | LLM providers — OpenAI, DeepSeek, Anthropic |
| **Module 5** | LangChain runtime — invoke, stream, batch, `astream_events`, structured output |
| **Module 6** | Semantic search — Embeddings, keyword vs semantic retrieval |
| **Module 7** | RAG Agent — `@tool`, `create_agent`, when to search vs answer |
| **Games** | Prompt Detective, Retriever Treasure Hunt, Output Parser Fix-It, Events Lab, Semantic Search Lab, RagAgentLab |
| **Teacher view** | Per-student progress, completion, accuracy |
| **Safety** | Age-appropriate prompts, banned-topic filter, response guardrails |
| **Multi-tenant** | `tenant_id` on all data; isolation tests required |

## Out of Scope (Phase 2+)

- Full billing / Stripe
- Advanced LangChain beyond single RAG Agent — SQL agents, LangGraph multi-agent (Lesson 8+)
- Parent portal, scheduling, attendance
- English UI toggle (content is Chinese-first; i18n hooks only)
- Production pgvector cluster (MVP uses in-memory / SQLite vector index)

## Bounded Contexts

| Context | Scope |
|---------|--------|
| `identity` | Demo tenant, student/teacher roles (JWT-lite for MVP) |
| `learning` | Progress, attempts, game sessions |
| `content` | Courses, lessons, exercises, knowledge documents |
| `ai_tutor` | LangChain chains, RAG pipeline, safety filters |
| `billing` | Placeholder only |

## Acceptance Criteria

1. Students complete ≥3 interactive lessons end-to-end.
2. RAG lesson shows retrieval evidence and grounded answers.
3. Teachers view student progress dashboard.
4. CI: lint, type-check, tests, coverage ≥80% (domain ≥90%).
5. Tenant isolation verified by automated tests.

## Assumptions

- Build in `/Users/brandyxie/Downloads/09Education/AI_LLM`.
- Stack: Next.js frontend + FastAPI backend + LangChain.
- OpenAI-compatible API optional; mock LLM when no API key.

## Lesson 7

RAG Agent module: `@tool`, `create_agent`, `RagAgentLab`, and `POST /api/v1/ai/rag-agent/chat`.  
Roadmap: [docs/04-lesson7-rag-agent-roadmap.md](docs/04-lesson7-rag-agent-roadmap.md).  
Pedagogy: [docs/05-lesson3-6-7-pedagogy.ipynb](docs/05-lesson3-6-7-pedagogy.ipynb).
