# Teen AI Lab — LLM, LangChain & RAG

An **English-first** learning platform for **middle school teens (~11–14)** that teaches **LLM fundamentals**, **LangChain**, and **introductory RAG** through visual explainers and mini-labs.

**Course A (Foundation)** is shipped today (Lessons 1–7). **Course B (Agents & Graphs)** — Deep Agents, SQL agents, multi-agent systems, LangGraph, and LangSmith — is planned next. See [docs/06-teen-curriculum-roadmap.md](docs/06-teen-curriculum-roadmap.md).

## What students learn (Course A)

| Module | Lesson | Core concepts |
|--------|--------|---------------|
| LLM basics | Lesson 1: Meet the Model | What an LLM is, temperature as a creativity dial, clear vs vague prompts |
| LangChain core | Lesson 2: Naming Master | `PromptTemplate` → LLM → `OutputParser` |
| Intro RAG | Lesson 3: RAG Open-Book | Document → chunk → embed → retrieve → answer, with visible evidence |
| LLM providers | Lesson 4: Multi-Model Access | OpenAI, DeepSeek, Anthropic via LangChain |
| LangChain runtime | Lesson 5: Events & Structured Output | `invoke` / `stream` / `batch` / `astream_events`, `with_structured_output` |
| Semantic search | Lesson 6: Semantic Search | Embeddings, indexing, keyword vs semantic retrieval |
| RAG Agent | Lesson 7: RAG Agent | `@tool`, `create_agent`, when to search vs answer |

## Coming next (Course B)

| Module | Focus |
|--------|--------|
| Lesson 8 | Deep Agents — plan, tools, subagents |
| Lesson 9 | SQL Agent — query a sandboxed school DB with human-in-the-loop |
| Lesson 10 | Multi-agent — specialist roles and handoffs |
| Lesson 11–12 | LangGraph theory + hands-on custom graphs |
| Lesson 13 | LangSmith — trace, evaluate, and optimize agent workflows |

Full syllabus: [docs/06-teen-curriculum-roadmap.md](docs/06-teen-curriculum-roadmap.md). LangSmith classroom playbook: [docs/07-langsmith-in-projects.md](docs/07-langsmith-in-projects.md).

## Python reference (Course A)

Each lesson includes **Code reference** panels with runnable Python from [`course_code/`](course_code/):

| Section | File | LangChain APIs |
|---------|------|----------------|
| 1.1 | `ch01_naming_master/1_1_prompt_and_chat.py` | `PromptTemplate`, `ChatOpenAI` |
| 1.2 | `ch01_naming_master/1_2_output_parser.py` | `BaseOutputParser` |
| 1.3 | `ch01_naming_master/1_3_full_chain.py` | `OpenAI` + parser chain |
| 2.1 | `ch02_providers/2_1_openai.py` | OpenAI integration |
| 2.2 | `ch02_providers/2_2_deepseek.py` | DeepSeek integration |
| 2.3 | `ch02_providers/2_3_anthropic.py` | Anthropic integration |
| 3.0–3.4 | `ch03_langchain_runtime/` | invoke, stream, batch, astream_events, structured output |
| 4.1–4.4 | `ch04_semantic_search/` | Embeddings, Chroma index, semantic search, keyword compare |
| 5.1–5.4 | `ch05_rag_agent/` | `@tool`, search tool, `create_agent`, agent events |

```bash
cd course_code && pip install -r requirements.txt
python ch01_naming_master/1_1_prompt_and_chat.py
```

Further reading: [LangChain Python Learn](https://docs.langchain.com/oss/python/learn)

## Interactive mini-labs

| Lab | Where | What it teaches |
|-----|-------|-----------------|
| **Prompt Detective** | Lesson 1 | Pick the clearer prompt — specific beats vague |
| **Naming Master Lab** | Lesson 2 | Run a real LangChain chain; watch each step animate |
| **Parser Fix-It** | Lesson 2 | Turn messy LLM text into a clean comma-separated list |
| **RAG Playground** | Lesson 3 | Ask questions; see retrieved chunks and grounded answers |
| **Retriever Treasure Hunt** | Lesson 3 | Find the most relevant chunk from a pile of decoys |
| **Events Lab** | Lesson 5 | Try invoke, stream, batch, astream_events, structured output live |
| **Semantic Search Lab** | Lesson 6 | Side-by-side keyword vs semantic retrieval with scores |
| **RagAgentLab** | Lesson 7 | Chat with visible tool-call trace — model decides when to search |

## Key features

- **LangChain chain visualizer** — step-by-step flow: prompt → model → parser (or retrieve → generate), with latency and optional token counts
- **RAG with evidence cards** — students see which knowledge snippets the AI used before it answers
- **Teacher dashboard** — per-student progress, scores, completion, and time on task
- **Teen-safe by design** — age-appropriate system prompts, banned-topic filtering, sanitized outputs
- **Demo mode** — works without an API key using a mock LLM (great for classrooms)
- **Multi-tenant ready** — all data scoped by `tenant_id` with isolation tests

## Tech stack

| Layer | Stack |
|-------|--------|
| Frontend | Next.js 15, React 19, TypeScript, Tailwind CSS |
| Backend | FastAPI, SQLAlchemy (async), LangChain |
| Database | SQLite (local dev); PostgreSQL-ready |
| Tests | pytest (backend), Jest + RTL (frontend) |

## Quick start

```bash
cp .env.example .env
make install

# Terminal 1 — API at http://localhost:8000
make backend

# Terminal 2 — app at http://localhost:3000
make frontend

# Optional: seed demo progress for the teacher dashboard
make seed
```

Set `OPENAI_API_KEY` in `.env` to use a live LLM. Leave it empty for demo/mock mode.

## App routes

| Page | URL |
|------|-----|
| Home | `/` |
| Course list | `/lessons` |
| Lesson 1 — AI basics + Prompt Detective | `/lessons/lesson-llm-basics` |
| Lesson 2 — Naming Master + Parser Fix-It | `/lessons/lesson-naming-master` |
| Lesson 3 — RAG concept + Treasure Hunt (shared retrieval with L6) | `/lessons/lesson-intro-rag` |
| Lesson 4 — OpenAI / DeepSeek / Anthropic | `/lessons/lesson-llm-providers` |
| Lesson 5 — LangChain runtime (invoke, stream, events) | `/lessons/lesson-langchain-events` |
| Lesson 6 — Semantic search (embeddings, keyword vs semantic) | `/lessons/lesson-semantic-search` |
| Lesson 7 — RAG Agent (tools + create_agent) | `/lessons/lesson-rag-agent` |
| Teacher dashboard | `/teacher` |

**Recommended teen path** (display order on `/lessons` — `order_index` unchanged):

```
L1 → L2 → L4 → L5 → L6 → L7 → L3 (RAG recap)
```

Concept → mechanism → agent → then revisit RAG as a product story.  
Lesson 3 teaches the RAG *concept*; Lesson 6 the *retrieval mechanism*; Lesson 7 *agent decision* (when to search). L3 and L6 share `SemanticSearchService` and the same knowledge corpus.

## API (backend)

| Endpoint | Purpose |
|----------|---------|
| `GET /health` | Health check |
| `GET /api/v1/lessons` | List lessons |
| `GET /api/v1/lessons/{id}` | Lesson detail + reference code snippets |
| `GET /api/v1/code-snippets` | All course reference code |
| `GET /api/v1/code-snippets/{id}` | One snippet (e.g. `2.1`) |
| `POST /api/v1/ai/naming-master` | Run Naming Master chain (returns trace) |
| `POST /api/v1/ai/rag/query` | RAG query with evidence |
| `POST /api/v1/ai/semantic-search` | Keyword vs semantic search (Lesson 6) |
| `POST /api/v1/ai/rag-agent/chat` | RAG Agent chat with tool-call trace (Lesson 7) |
| `POST /api/v1/learning/attempts` | Submit exercise attempt |
| `GET /api/v1/learning/teacher/dashboard` | Teacher progress view |

Headers: `X-Tenant-Id` (default demo tenant), `X-User-Role: teacher` for the dashboard.

Interactive API docs: http://localhost:8000/docs

## Project layout

```
AI_LLM/
├── course_code/      # Runnable LangChain reference scripts (§1.1–5.4)
├── backend/          # FastAPI + LangChain (DDD layers)
├── frontend/         # Next.js student UI + teacher dashboard
├── docs/             # MVP scope, architecture, curriculum, operations
├── Makefile          # install, lint, test, dev, seed
└── .github/workflows # CI (lint, test, build)
```

## Development

```bash
make lint    # ruff, mypy, eslint, tsc
make test    # pytest + jest (≥80% backend coverage)
```

## Documentation

- [MVP scope](docs/01-mvp-scope.md)
- [Architecture](docs/02-architecture.md)
- [Operations & deployment](docs/03-operations.md)
- [Lesson 7 roadmap — RAG Agent](docs/04-lesson7-rag-agent-roadmap.md)
- [Lesson 3 / 6 / 7 pedagogy](docs/05-lesson3-6-7-pedagogy.ipynb)
- [Teen curriculum roadmap (L1–L13)](docs/06-teen-curriculum-roadmap.md)
- [LangSmith in projects](docs/07-langsmith-in-projects.md)

## License

Educational use — see project maintainers for licensing details.
