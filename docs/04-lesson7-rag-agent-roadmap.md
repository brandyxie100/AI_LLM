# Lesson 7 — RAG Agent (Tools + `create_agent`)

## Status

| Field | Value |
|-------|--------|
| **State** | **MVP implemented** (course code + backend + frontend + tests) |
| **Branch** | `feature/shared-rag-agent-lesson7` |
| **Base** | Branched from L1–L6 work (`feature/optimization-parser-fixit-live`); merge L6 → `main` before L7 PR |
| **Lesson ID** | `lesson-rag-agent` |
| **Order index** | `7` (after Lesson 6; no reorder of L3) |
| **Pedagogy** | See [05-lesson3-6-7-pedagogy.ipynb](./05-lesson3-6-7-pedagogy.ipynb) |

Aligns with [LangChain Learn → RAG Agent](https://docs.langchain.com/oss/python/learn) and [Build a RAG agent](https://docs.langchain.com/oss/python/langchain/rag).

### Position in the course arc

| Lesson | Role | Student takeaway |
|--------|------|------------------|
| **L3** RAG 概念 | RAG **应用课** | Fixed pipeline: retrieve → generate; evidence cards |
| **L6** 语义搜索 | **检索引擎课** | Embeddings, similarity, keyword vs semantic |
| **L7** RAG Agent | **Agent 决策课** | Model chooses: answer directly **or** call search tool |

L7 wraps L6 retrieval as a `@tool` and lets the model decide **when** to search — not a repeat of L3’s fixed RAG pipeline.

---

## Prerequisites (Lessons 5–6)

- Embeddings and vector indexing (`course_code/ch04_semantic_search/`)
- Keyword vs semantic retrieval (`SemanticSearchLab`)
- Structured output and runtime events (`EventsLab`, `ch03_langchain_runtime/`)
- Shared corpus + `SemanticSearchService` (same engine as L3 retrieve step)

---

## Learning objectives

1. Define a **tool** with `@tool`, type hints, and a clear docstring (model decides when to call it)
2. Wrap Lesson 6 search as `search_knowledge_base(query: str) -> str`
3. Use **`create_agent`** so the model chooses: answer directly vs call search tool
4. Observe tool calls via **`astream_events(version="v2")`** (reuse Events Lab patterns)

---

## `course_code/ch05_rag_agent/`

| File | Snippet ID | Topic |
|------|------------|--------|
| `5_1_define_tool.py` | `5.1` | `@tool` decorator, type hints, docstring |
| `5_2_search_tool.py` | `5.2` | Chroma search tool over `SHARED_KNOWLEDGE_CORPUS` |
| `5_3_rag_agent.py` | `5.3` | `create_agent` + search tool |
| `5_4_agent_events.py` | `5.4` | `astream_events` to log tool invocations |

Run from repo root (requires `OPENAI_API_KEY` for reliable tool calling):

```bash
cd course_code && pip install -r requirements.txt
python ch05_rag_agent/5_1_define_tool.py
```

---

## Platform deliverables

### Backend (`ai_tutor` context)

| Item | Path / notes |
|------|----------------|
| `LessonModule.RAG_AGENT` | `backend/app/domain/shared.py` |
| Catalog entry | `backend/app/infrastructure/content/catalog.py` — `lesson-rag-agent`, `order_index=7` |
| Code snippets | `backend/app/infrastructure/content/code_registry.py` — `5.1`–`5.4` |
| Agent service | `backend/app/infrastructure/ai/rag_agent_service.py` (new) — wraps `SemanticSearchService` as tool |
| API | `POST /api/v1/ai/rag-agent/chat` — message in, answer + tool-call trace out |
| Schemas | `backend/app/api/schemas.py` — request/response DTOs |
| Deps | `backend/app/api/deps.py` — wire service singleton |
| Tests | Unit: tool + agent mock; integration: API + tenant isolation |

### Frontend

| Item | Path / notes |
|------|----------------|
| `RagAgentLab` | `frontend/src/components/RagAgentLab.tsx` — chat UI, tool-call trace |
| Lesson page wiring | `frontend/src/app/lessons/[id]/page.tsx` |
| API client | `frontend/src/lib/api.ts` |
| Learning path | `frontend/src/lib/learningPaths.ts` — coder path: … → L6 → **L7** → L3 |
| Teacher labels | `frontend/src/app/teacher/page.tsx` |

### Lesson copy (draft)

- **Title:** 第七课：RAG Agent — AI 自己决定要不要查资料
- **Summary:** 把第六课的语义搜索封装成 Tool，用 `create_agent` 让模型选择「直接答」或「先搜再答」。观察 `astream_events` 里的 tool 调用。
- **Exercise:** `ex-rag-agent-lab` — RagAgentLab with sample prompts (greeting vs knowledge question)

---

## Implementation checklist

Use this order (test-first per project workflow):

- [x] **Phase 1 — Course code:** `ch05_rag_agent/5_1`–`5_4` runnable scripts
- [x] **Phase 2 — Domain & service:** `RagAgentService`, tool wrapping `SemanticSearchService.search`
- [x] **Phase 3 — API:** `POST /api/v1/ai/rag-agent/chat` + schemas + integration tests
- [x] **Phase 4 — Content:** catalog, `code_registry`, snippet files on disk
- [x] **Phase 5 — Frontend:** `RagAgentLab`, lesson page, API types
- [x] **Phase 6 — Docs & paths:** README, `learningPaths`, pedagogy notebook, architecture
- [x] **Phase 7 — CI:** `ruff`, `mypy`, pytest (≥80% coverage), lesson count tests (`7` lessons)

---

## API sketch

```http
POST /api/v1/ai/rag-agent/chat
X-Tenant-Id: demo-tenant-001

{ "message": "什么是 RAG？" }

→ 200
{
  "answer": "...",
  "tool_calls": [{ "name": "search_knowledge_base", "input": "...", "output": "..." }],
  "trace": [...],
  "used_mock": false,
  "llm_provider": "OpenAI"
}
```

Demo mode (no API key): rule-based mock — greetings skip search; knowledge questions call `search_knowledge_base` with demo embeddings (same as L3/L6).

---

## Teen track notes

- Requires OpenAI (or configured) API key for **reliable** tool calling; document in lesson UI
- Reuse kid-safe filters from `ai_tutor` (`check_input_safe`, `sanitize_for_kids`)
- Single-agent scope only — no LangGraph subagents until Lesson 8+

---

## Out of scope for Lesson 7

- SQL Agent, Voice Agent, multi-agent handoffs
- LangGraph custom graphs (Lesson 8+)
- Changing L3 `order_index` or merging L3/L6 into one lesson

---

## Related documents

- [05-lesson3-6-7-pedagogy.ipynb](./05-lesson3-6-7-pedagogy.ipynb) — L3 / L6 / L7 positioning and UI copy
- [01-mvp-scope.md](./01-mvp-scope.md) — Module 7 in scope
- [02-architecture.md](./02-architecture.md) — RAG Agent flow diagram
- [course_code/README.md](../course_code/README.md) — Chapter 5 scripts
