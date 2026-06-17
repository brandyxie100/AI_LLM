# Chapter 5 — RAG Agent (Lesson 7)

| File | Snippet | Topic |
|------|---------|--------|
| `5_1_define_tool.py` | `5.1` | `@tool` decorator, type hints, docstring |
| `5_2_search_tool.py` | `5.2` | Chroma search tool over kid-safe corpus |
| `5_3_rag_agent.py` | `5.3` | `create_agent` + search tool |
| `5_4_agent_events.py` | `5.4` | `astream_events` to log tool invocations |

**Prerequisites:** Chapter 4 (semantic search) and Chapter 3 (`astream_events`).

**Requires:** `OPENAI_API_KEY` in repo-root `.env` for reliable live tool calling.  
The web app **RagAgentLab** also works in demo mode without a key (rule-based mock).

**Pedagogy:** [docs/05-lesson3-6-7-pedagogy.ipynb](../../docs/05-lesson3-6-7-pedagogy.ipynb) — how L3/L6/L7 differ.

```bash
cd course_code && pip install -r requirements.txt
python ch05_rag_agent/5_1_define_tool.py
```
