# Teen Curriculum Roadmap — Course A & Course B

English-first syllabus for middle school teens (~11–14). Aligned with [LangChain Python Learn](https://docs.langchain.com/oss/python/learn).

| Field | Value |
|-------|--------|
| **Audience** | Middle school teens; STEM-lab tone |
| **Language** | English-first (docs now; app UI migration follow-up) |
| **Course A** | Lessons 1–7 — Foundation (**MVP / shipped**) |
| **Course B** | Lessons 8–13 — Agents, graphs & observability (**planned**) |

---

## Learning path (recommended)

```
Course A:  L1 → L2 → L4 → L5 → L6 → L7 → L3 (RAG recap)
Course B:  L8 → L9 → L10 → L11 → L12 → L13
```

```mermaid
flowchart TB
  subgraph courseA [Course_A_Foundation]
    L1[L1_LLM_Basics]
    L2[L2_Chains_Parsers]
    L3[L3_RAG_Concept]
    L4[L4_Providers]
    L5[L5_Runtime_Events]
    L6[L6_Semantic_Search]
    L7[L7_RAG_Agent]
  end
  subgraph courseB [Course_B_Agents_Graphs]
    L8[L8_Deep_Agents]
    L9[L9_SQL_Agent]
    L10[L10_Multi_Agent]
    L11[L11_LangGraph_Theory]
    L12[L12_LangGraph_Practice]
    L13[L13_LangSmith_Optimize]
  end
  L7 --> L8
  L6 --> L9
  L8 --> L10
  L7 --> L11
  L11 --> L12
  L12 --> L13
```

---

## Course A — Foundation (shipped)

Pedagogy for L3 / L6 / L7: [05-lesson3-6-7-pedagogy.ipynb](./05-lesson3-6-7-pedagogy.ipynb).

| Lesson | Title | Objectives | Lab / artifacts | Docs anchor |
|--------|-------|------------|-----------------|-------------|
| **L1** | Meet the Model | Explain what an LLM is; use temperature; write specific prompts | Prompt Detective | — |
| **L2** | Naming Master | Build PromptTemplate → LLM → OutputParser | Naming Master Lab, Parser Fix-It | LangChain prompts / parsers |
| **L3** | RAG Open-Book | Explain why RAG; read evidence cards; grounded answers | RAG Playground, Treasure Hunt | Intro RAG concept |
| **L4** | Multi-Model Access | Call OpenAI / DeepSeek / Anthropic via LangChain | Code panels `2.1`–`2.3` | Chat model integrations |
| **L5** | Events & Structured Output | Use invoke / stream / batch / astream_events / structured output | Events Lab | Runtime APIs |
| **L6** | Semantic Search | Embeddings; keyword vs semantic; shared corpus | Semantic Search Lab | [Semantic Search](https://docs.langchain.com/oss/python/langchain/knowledge-base) |
| **L7** | RAG Agent | `@tool`, `create_agent`, decide when to search | RagAgentLab | [RAG Agent](https://docs.langchain.com/oss/python/deepagents/rag) |

**Course A takeaway:** Students can run a fixed RAG pipeline, explain retrieval, and use a tool-calling agent that chooses when to search.

---

## Course B — Agents, Graphs & Observability (planned)

Not implemented in product code yet. Each row is a future lesson ticket.

### L8 — Deep Agents

| Field | Detail |
|-------|--------|
| **Objectives** | Use `create_deep_agent`; see planning, tools, filesystem context, and subagent delegation |
| **Suggested lab** | DeepAgentLab — multi-step research task with visible plan + subagent trace |
| **course_code** | `ch06_deep_agents/` (planned) |
| **Docs** | [Deep Agents overview](https://docs.langchain.com/oss/python/deepagents/overview) |
| **Prerequisites** | L7 |

### L9 — SQL Agent

| Field | Detail |
|-------|--------|
| **Objectives** | Query a **sandboxed school demo DB**; require human-in-the-loop before writes |
| **Suggested lab** | SqlAgentLab — natural language → SQL preview → approve/reject |
| **course_code** | `ch07_sql_agent/` (planned) |
| **Docs** | [SQL Agent](https://docs.langchain.com/oss/python/langchain/sql-agent) |
| **Prerequisites** | L5, L6, L7 |
| **Safety** | Read-only by default; writes only after HITL; no connection to production data |

### L10 — Multi-agent systems

| Field | Detail |
|-------|--------|
| **Objectives** | Specialist roles (e.g. researcher → writer → reviewer); handoffs and shared state |
| **Suggested lab** | MultiAgentLab — watch role handoffs on a short report task |
| **course_code** | `ch08_multi_agent/` (planned) |
| **Docs** | [Multi-agent patterns](https://docs.langchain.com/oss/python/langchain/multi-agent) (Learn) |
| **Prerequisites** | L8 |

### L11 — LangGraph theory

| Field | Detail |
|-------|--------|
| **Objectives** | State, nodes, edges, checkpoints, interrupts; graphs as controllable workflows |
| **Suggested lab** | GraphVisualizer — step through a toy graph (no custom code required) |
| **course_code** | `ch09_langgraph_theory/` (planned) |
| **Docs** | [LangGraph overview](https://docs.langchain.com/oss/python/langgraph/overview) |
| **Prerequisites** | L7 |

### L12 — LangGraph practice

| Field | Detail |
|-------|--------|
| **Objectives** | Build a small custom RAG or SQL graph; compare to L7 `create_agent` |
| **Suggested lab** | GraphBuilderLab — assemble nodes; run with checkpoint + interrupt |
| **course_code** | `ch10_langgraph_practice/` (planned) |
| **Docs** | [Agentic RAG](https://docs.langchain.com/oss/python/langgraph/agentic-rag), custom SQL agent |
| **Prerequisites** | L11 |

### L13 — LangSmith: optimize agent workflows

| Field | Detail |
|-------|--------|
| **Objectives** | Instrument runs; read traces; measure latency/tokens; add evals; iterate prompts/tools |
| **Suggested lab** | TraceClinic — inspect a failing agent loop and fix it with evidence |
| **course_code** | `ch11_langsmith/` (planned) |
| **Playbook** | [07-langsmith-in-projects.md](./07-langsmith-in-projects.md) |
| **Prerequisites** | L12 (or L7 for a lighter track) |

---

## Teen-safe constraints (Course B)

1. **Sandboxed demo DB** for SQL — never arbitrary SQL against production.
2. **Demo / mock mode** when no API key — Deep Agents and graphs degrade gracefully.
3. **HITL** for destructive or write tools (SQL writes, file deletes).
4. **Content filters** remain in `ai_tutor` (`check_input_safe`, `sanitize_for_kids` → teen-appropriate tone).
5. **No Voice Agent** in this roadmap (deferred).
6. Single-tenant classroom demos OK; multi-tenant isolation still required for stored progress.

---

## Out of scope

- Voice Agent
- Billing / Stripe
- Parent portal
- Production multi-agent orchestration platforms
- Full English UI string migration (tracked separately from this syllabus)

---

## Implementation order (when coding starts)

1. L9 SQL Agent (reuses tools + HITL patterns; strong classroom demo)
2. L11–L12 LangGraph (theory then practice)
3. L8 Deep Agents (builds on L7 + subagents)
4. L10 Multi-agent
5. L13 LangSmith (capstone across prior agents)

Adjust if classroom priority changes; keep L13 last so students have real traces to optimize.

---

## Related documents

- [01-mvp-scope.md](./01-mvp-scope.md) — Course A in MVP; Course B Phase 2+
- [02-architecture.md](./02-architecture.md) — planned API surfaces
- [05-lesson3-6-7-pedagogy.ipynb](./05-lesson3-6-7-pedagogy.ipynb) — L3 / L6 / L7 instructor guide
- [07-langsmith-in-projects.md](./07-langsmith-in-projects.md) — LangSmith classroom playbook
- [04-lesson7-rag-agent-roadmap.md](./04-lesson7-rag-agent-roadmap.md) — L7 implementation status
