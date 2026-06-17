# Lesson 7 Roadmap — RAG Agent (Tools + create_agent)

## Status

Planned follow-up to **Lesson 6: Semantic Search**. Aligns with [LangChain Learn → RAG Agent](https://docs.langchain.com/oss/python/learn) and the [Build a RAG agent](https://docs.langchain.com/oss/python/langchain/rag) tutorial.

## Prerequisites (completed in Lesson 6)

- Embeddings and vector indexing (`ch04_semantic_search/`)
- Keyword vs semantic retrieval (`SemanticSearchLab`)
- Structured output and runtime events (Lessons 5–6)

## Learning objectives

1. Define a **tool** with `@tool` and a clear docstring (model decides when to call it)
2. Wrap Lesson 6 search as `search_knowledge_base(query: str) -> str`
3. Use **`create_agent`** so the model chooses: answer directly vs call search tool
4. Observe tool calls via **`astream_events`** (reuse Events Lab patterns)

## Proposed `course_code/ch05_rag_agent/`

| File | Topic |
|------|--------|
| `5_1_define_tool.py` | `@tool` decorator, type hints, docstring |
| `5_2_search_tool.py` | Chroma search tool over kid-safe corpus |
| `5_3_rag_agent.py` | `create_agent` + search tool |
| `5_4_agent_events.py` | `astream_events` to log tool invocations |

## Platform deliverables

- Lesson `lesson-rag-agent` in [`catalog.py`](../backend/app/infrastructure/content/catalog.py)
- `RagAgentLab` — chat UI with visible tool-call trace
- Backend: agent service using existing semantic index + multi-provider LLM fallback
- Snippets `5.1`–`5.4` in [`code_registry.py`](../backend/app/infrastructure/content/code_registry.py)

## Teen track notes

- Requires OpenAI (or configured) API key for reliable tool calling
- Keep corpus kid-safe; reuse safety filters from `ai_tutor` services
- Single-agent scope only (no LangGraph subagents until later)

## Out of scope for Lesson 7

- SQL Agent, Voice Agent, multi-agent handoffs
- LangGraph custom graphs (Lesson 8+)
