# 课程配套代码 (Course Reference Code)

Runnable Python examples for older students learning to code with LangChain.

## Chapter 1 — 起名大师 (Naming Master)

| File | Topic |
|------|--------|
| `ch01_naming_master/1_1_prompt_and_chat.py` | `PromptTemplate` + `ChatOpenAI` |
| `ch01_naming_master/1_2_output_parser.py` | Custom `BaseOutputParser` |
| `ch01_naming_master/1_3_full_chain.py` | Full chain: prompt → `OpenAI` → parser |

## Chapter 2 — 模型接入 (Provider Integration)

| File | Topic |
|------|--------|
| `ch02_providers/2_1_openai.py` | OpenAI `ChatOpenAI` |
| `ch02_providers/2_2_deepseek.py` | DeepSeek `ChatDeepSeek` |
| `ch02_providers/2_3_anthropic.py` | Anthropic `ChatAnthropic` |

## Chapter 3 — 运行时事件与结构化输出 (Runtime Events & Structured Output)

| File | Topic |
|------|--------|
| `ch03_langchain_runtime/3_0_all_events_overview.py` | invoke / stream / batch / astream_events 总览 |
| `ch03_langchain_runtime/3_1_invoke.py` | `invoke()` 同步一次性调用 |
| `ch03_langchain_runtime/3_2_stream_and_batch.py` | `stream()` 与 `batch()` |
| `ch03_langchain_runtime/3_3_astream_events.py` | `astream_events(version="v2")` 标准化事件标签 |
| `ch03_langchain_runtime/3_4_structured_output.py` | `with_structured_output()` Pydantic 结构化输出 |

## Chapter 4 — 语义搜索 (Semantic Search)

| File | Topic |
|------|--------|
| `ch04_semantic_search/4_1_embeddings.py` | `OpenAIEmbeddings` — text to vectors |
| `ch04_semantic_search/4_2_document_index.py` | Split + Chroma indexing pipeline |
| `ch04_semantic_search/4_3_semantic_search.py` | `similarity_search_with_score` |
| `ch04_semantic_search/4_4_keyword_vs_semantic.py` | Keyword vs semantic comparison |

## Chapter 5 — RAG Agent (Lesson 7)

| File | Topic |
|------|--------|
| `ch05_rag_agent/5_1_define_tool.py` | `@tool` decorator, type hints, docstring |
| `ch05_rag_agent/5_2_search_tool.py` | Chroma search tool over kid-safe corpus |
| `ch05_rag_agent/5_3_rag_agent.py` | `create_agent` + search tool |
| `ch05_rag_agent/5_4_agent_events.py` | `astream_events` to log tool invocations |

See [docs/04-lesson7-rag-agent-roadmap.md](../docs/04-lesson7-rag-agent-roadmap.md) and [docs/05-lesson3-6-7-pedagogy.ipynb](../docs/05-lesson3-6-7-pedagogy.ipynb).

## Setup

```bash
cd course_code
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
```

API keys live in the **repo root** `.env` (one level above `course_code/`). Scripts load it automatically — you do not need to `export` variables manually.

```bash
# from repo root
cp .env.example .env   # then fill in OPENAI_API_KEY, etc.
python course_code/ch01_naming_master/1_1_prompt_and_chat.py
```

## Further reading

- [LangChain Python Learn](https://docs.langchain.com/oss/python/learn) — official concepts guide
- [Prompt templates](https://docs.langchain.com/oss/python/langchain/prompts) — `PromptTemplate` docs
- [ChatOpenAI integration](https://docs.langchain.com/oss/python/integrations/chat/openai)

These snippets also appear in the web app under **编程参考** on each lesson page.
