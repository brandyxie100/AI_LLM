# 小小AI探险家 (Kid AI Education SaaS)

A kid-friendly learning platform that teaches **LLM fundamentals**, **LangChain**, and **intro RAG** to students ages 8–12 (game track) and **13+** (coder track with runnable Python).

**Course:** 小小AI探险家 — learn big language models, LangChain chains, and RAG through play.

## What students learn

| Module | Lesson | Core concepts |
|--------|--------|---------------|
| 🤖 LLM basics | 第一课：认识AI小助手 | What an LLM is, temperature as a “creativity dial”, good vs. vague prompts |
| 🔗 LangChain core | 第二课：起名大师 2.0 | `PromptTemplate` → LLM → `OutputParser`, the classic naming-master chain |
| 🔍 Intro RAG | 第三课：RAG 寻宝记 | Document → chunk → embed → retrieve → answer, with visible evidence |
| 🔌 LLM providers | 第四课：多模型接入 | OpenAI, DeepSeek, Anthropic via LangChain |
| ⚡ LangChain runtime | 第五课：事件标签与结构化输出 | `invoke` / `stream` / `batch` / `astream_events`, `with_structured_output` |
| 🔎 Semantic search | 第六课：语义搜索 | Embeddings, Chroma indexing, keyword vs semantic retrieval |
| 🤖 RAG Agent | 第七课：RAG Agent | `@tool`, `create_agent`, when to search vs answer *(in development)* |

## Coder track (older students)

Each lesson includes **编程参考** panels with runnable Python from [`course_code/`](course_code/):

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
| 5.1–5.4 | `ch05_rag_agent/` | `@tool`, search tool, `create_agent`, agent events *(Lesson 7)* |

```bash
cd course_code && pip install -r requirements.txt
python ch01_naming_master/1_1_prompt_and_chat.py
```

Further reading: [LangChain Python Learn](https://docs.langchain.com/oss/python/learn)

## Interactive mini-games

| Game | Where | What it teaches |
|------|-------|-----------------|
| 🕵️ **提示词侦探** (Prompt Detective) | Lesson 1 | Pick the clearer prompt — specific beats vague |
| ✨ **起名大师互动** (Naming Master Lab) | Lesson 2 | Run a real LangChain chain; watch each step animate |
| 🔧 **解析器修修乐** (Parser Fix-It) | Lesson 2 | Turn messy LLM text into a clean comma-separated list |
| 🔎 **RAG 问答实验室** (RAG Playground) | Lesson 3 | Ask questions; see retrieved chunks and grounded answers |
| 🏴‍☠️ **检索寻宝** (Retriever Treasure Hunt) | Lesson 3 | Find the most relevant chunk from a pile of decoys |
| ⚡ **运行时实验室** (Events Lab) | Lesson 5 | Try invoke, stream, batch, astream_events, structured output live |
| 🔎 **语义搜索实验室** (Semantic Search Lab) | Lesson 6 | Side-by-side keyword vs semantic retrieval with scores |
| 🤖 **RAG Agent 实验室** (RagAgentLab) | Lesson 7 *(in dev)* | Chat with visible tool-call trace — model decides when to search |

## Key features

- **LangChain chain visualizer** — step-by-step flow: prompt → model → parser (or retrieve → generate), with latency and optional token counts
- **RAG with evidence cards** — students see which knowledge snippets the AI used before it answers
- **Teacher dashboard** — per-student progress, scores, completion, and time on task
- **Kid-safe by design** — age-appropriate system prompts, banned-topic filtering, sanitized outputs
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
| Lesson 2 — 起名大师 + Parser Fix-It | `/lessons/lesson-naming-master` |
| Lesson 3 — RAG concept + Treasure Hunt (shared retrieval with L6) | `/lessons/lesson-intro-rag` |
| Lesson 4 — OpenAI / DeepSeek / Anthropic | `/lessons/lesson-llm-providers` |
| Lesson 5 — LangChain runtime (invoke, stream, events) | `/lessons/lesson-langchain-events` |
| Lesson 6 — Semantic search (embeddings, keyword vs semantic) | `/lessons/lesson-semantic-search` |
| Lesson 7 — RAG Agent (tools + create_agent) *(in development)* | `/lessons/lesson-rag-agent` |
| Teacher dashboard | `/teacher` |

**Learning paths** (on `/lessons`, display-only — `order_index` unchanged):

- **Game path:** L1 → L2 → L3 (concepts first)
- **Coder path:** L1 → L2 → L4 → L5 → L6 → L7 → L3 (mechanism → agent → RAG recap)

Lesson 3 teaches the RAG *concept* (retrieve then generate). Lesson 6 teaches the *retrieval mechanism*; Lesson 7 teaches *agent decision* (when to search). L3 and L6 share `SemanticSearchService` and the same knowledge corpus.

## API (backend)

| Endpoint | Purpose |
|----------|---------|
| `GET /health` | Health check |
| `GET /api/v1/lessons` | List lessons |
| `GET /api/v1/lessons/{id}` | Lesson detail + reference code snippets |
| `GET /api/v1/code-snippets` | All course reference code |
| `GET /api/v1/code-snippets/{id}` | One snippet (e.g. `2.1`) |
| `POST /api/v1/ai/naming-master` | Run 起名大师 chain (returns trace) |
| `POST /api/v1/ai/rag/query` | RAG query with evidence |
| `POST /api/v1/ai/semantic-search` | Keyword vs semantic search (Lesson 6) |
| `POST /api/v1/ai/rag-agent/chat` | RAG Agent chat with tool-call trace *(Lesson 7, planned)* |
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
├── docs/             # MVP scope, architecture, operations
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

## License

Educational use — see project maintainers for licensing details.
