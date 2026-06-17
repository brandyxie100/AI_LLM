# Chapter 5 — RAG Agent (Lesson 7)

> **Status:** In development on branch `feature/shared-rag-agent-lesson7`.  
> See [docs/04-lesson7-rag-agent-roadmap.md](../../docs/04-lesson7-rag-agent-roadmap.md).

| File | Topic |
|------|--------|
| `5_1_define_tool.py` | `@tool` decorator, type hints, docstring |
| `5_2_search_tool.py` | Chroma search tool over kid-safe corpus |
| `5_3_rag_agent.py` | `create_agent` + search tool |
| `5_4_agent_events.py` | `astream_events` to log tool invocations |

**Prerequisites:** Chapter 4 (semantic search) and Chapter 3 (`astream_events`).

**Requires:** `OPENAI_API_KEY` in repo-root `.env` for reliable tool calling.
