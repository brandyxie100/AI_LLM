"""5.4 Agent 事件流 — astream_events 观察 Tool 调用.

Run: python course_code/ch05_rag_agent/5_4_agent_events.py

在 Agent 运行时打印关键事件：模型开始/结束、Tool 被调用等。
需要 OPENAI_API_KEY。
"""

import asyncio
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain.agents import create_agent  # noqa: E402
from langchain_chroma import Chroma  # noqa: E402
from langchain_core.documents import Document  # noqa: E402
from langchain_openai import ChatOpenAI, OpenAIEmbeddings  # noqa: E402
from langchain.tools import tool  # noqa: E402

KID_CORPUS = [
    "温度参数像创意开关：低=稳定，高=更有创意。",
    "RAG先检索资料再回答，像开卷考试。",
]

docs = [Document(page_content=text) for text in KID_CORPUS]
embeddings = OpenAIEmbeddings(
    model=os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)
_vector_store = Chroma.from_documents(
    docs,
    embeddings,
    collection_name="kid_ai_rag_agent_events",
)


@tool
def search_knowledge_base(query: str) -> str:
    """在知识库中语义搜索课程资料。问 RAG、温度、创意等课程问题时使用。"""
    hits = _vector_store.similarity_search(query, k=1)
    return hits[0].page_content if hits else "未找到资料。"


llm = ChatOpenAI(
    model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0,
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

agent = create_agent(
    model=llm,
    tools=[search_knowledge_base],
    system_prompt=(
        "少儿助教。回答课程知识题时必须先调用 search_knowledge_base，"
        "再基于返回的资料用简单中文回答。"
    ),
)

QUESTION = "什么是 RAG？请根据知识库回答。"


async def main() -> None:
    """Stream agent events and highlight tool-related steps."""
    print(f"=== astream_events · 问题: {QUESTION} ===\n")
    async for event in agent.astream_events(
        {"messages": [{"role": "user", "content": QUESTION}]},
        version="v2",
    ):
        name = event.get("event", "")
        if not name.startswith("on_"):
            continue
        # 只展示与模型 / 工具相关的关键事件
        if any(
            token in name
            for token in (
                "chat_model",
                "tool",
            )
        ):
            label = event.get("name", "")
            print(f"event={name} | name={label}")


if __name__ == "__main__":
    asyncio.run(main())




"""
Example output (truncated):
=== astream_events · 问题: 怎么让 AI 回答更有创意？ ===

event=on_chat_model_start | name=ChatOpenAI
event=on_tool_start | name=search_knowledge_base
event=on_tool_end | name=search_knowledge_base
event=on_chat_model_start | name=ChatOpenAI
event=on_chat_model_end | name=ChatOpenAI
"""
