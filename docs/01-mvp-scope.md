# MVP Scope — Teen AI Education SaaS

## Product Goal

An **English-first** SaaS platform for **middle school teens (~11–14)** that teaches LLM fundamentals, LangChain concepts, and introductory RAG through visual explainers and mini-labs.

Primary language: **English**. Chinese UI copy may remain temporarily in the shipped app; full string migration is a follow-up. Secondary locales can land later via i18n.

## Course boundary

| Course | Scope | Status |
|--------|--------|--------|
| **Course A — Foundation** | Lessons 1–7 (LLM → chains → RAG concept → providers → runtime → semantic search → RAG Agent) | **In MVP** |
| **Course B — Agents & Graphs** | Lessons 8–13 (Deep Agents, SQL Agent, multi-agent, LangGraph theory/practice, LangSmith) | **Phase 2+** — see [06-teen-curriculum-roadmap.md](./06-teen-curriculum-roadmap.md) |

## In Scope (MVP = Course A)

| Area | Deliverable |
|------|-------------|
| **Module 1** | LLM basics — temperature, prompts, model role |
| **Module 2** | LangChain — PromptTemplate, output parser, chain (Naming Master) |
| **Module 3** | Intro RAG — chunk → embed → retrieve → answer with evidence |
| **Module 4** | LLM providers — OpenAI, DeepSeek, Anthropic |
| **Module 5** | LangChain runtime — invoke, stream, batch, `astream_events`, structured output |
| **Module 6** | Semantic search — Embeddings, keyword vs semantic retrieval |
| **Module 7** | RAG Agent — `@tool`, `create_agent`, when to search vs answer |
| **Labs** | Prompt Detective, Retriever Treasure Hunt, Parser Fix-It, Events Lab, Semantic Search Lab, RagAgentLab |
| **Teacher view** | Per-student progress, completion, accuracy |
| **Safety** | Age-appropriate prompts for teens, banned-topic filter, response guardrails |
| **Multi-tenant** | `tenant_id` on all data; isolation tests required |

## Out of Scope (Phase 2+)

- Full billing / Stripe
- Course B implementation: Deep Agents, SQL agents, multi-agent, LangGraph labs, LangSmith classroom projects ([06-teen-curriculum-roadmap.md](./06-teen-curriculum-roadmap.md))
- Parent portal, scheduling, attendance
- Full English UI string migration (docs are English-first now; app strings follow)
- Voice Agent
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
- Tone: STEM-lab for teens — visual and playful, not primary-school cartoon.

## Related docs

- Curriculum roadmap (L1–L13): [06-teen-curriculum-roadmap.md](./06-teen-curriculum-roadmap.md)
- LangSmith project playbook: [07-langsmith-in-projects.md](./07-langsmith-in-projects.md)
- Lesson 7 RAG Agent: [04-lesson7-rag-agent-roadmap.md](./04-lesson7-rag-agent-roadmap.md)
- L3 / L6 / L7 pedagogy: [05-lesson3-6-7-pedagogy.ipynb](./05-lesson3-6-7-pedagogy.ipynb)
