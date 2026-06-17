"""5.3 RAG Agent — create_agent 让模型自己决定要不要搜.

Run: python course_code/ch05_rag_agent/5_3_rag_agent.py

对比两种问题：
1. 打招呼 → 模型应直接回答，不调用 search_knowledge_base
2. 课程知识 → 模型应调用 Tool 先搜再答

需要 OPENAI_API_KEY。
"""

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
    "LangChain链把提示词、模型、解析器串成流水线。",
    "Embedding把文字变成向量，意思相近的句子距离更近。",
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
    collection_name="kid_ai_rag_agent_chat",
)


@tool
def search_knowledge_base(query: str) -> str:
    """在少儿 AI 知识库中做语义搜索。

    当学生问课程相关知识（RAG、提示词、LangChain、温度、创意等）时使用。
    简单打招呼不需要调用本工具。
    """
    hits = _vector_store.similarity_search(query, k=2)
    if not hits:
        return "未找到相关资料。"
    return "\n".join(f"- {doc.page_content}" for doc in hits)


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
        "你是小小AI探险家的助教，用简单中文回答小学生。"
        "打招呼时直接友好回复；问课程知识时先调用 search_knowledge_base，"
        "再基于检索结果回答，不超过80字。"
    ),
)

DEMO_QUESTIONS = [
    "你好呀！我是小明。",
    "什么是 RAG？用小学生能懂的话解释。",
]


def run_question(question: str) -> str:
    """Invoke agent and return final assistant text."""
    result = agent.invoke(
        {"messages": [{"role": "user", "content": question}]},
    )
    last = result["messages"][-1]
    content = getattr(last, "content", str(last))
    return str(content)


for q in DEMO_QUESTIONS:
    print(f"\n=== 学生: {q} ===")
    print(f"助教: {run_question(q)}")




"""
Example output:
=== 学生: 你好呀！我是小明。 ===
助教: 你好小明！很高兴认识你～

=== 学生: 什么是 RAG？用小学生能懂的话解释。 ===
助教: RAG就像开卷考试：AI先查资料再回答，答案更准确哦！
"""
