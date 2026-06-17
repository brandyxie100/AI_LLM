"""5.2 搜索 Tool — 把第六课语义搜索封装成 @tool.

Run: python course_code/ch05_rag_agent/5_2_search_tool.py

需要 OPENAI_API_KEY（Embeddings + 可选后续 Agent 课）。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_chroma import Chroma  # noqa: E402
from langchain_core.documents import Document  # noqa: E402
from langchain_openai import OpenAIEmbeddings  # noqa: E402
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
    collection_name="kid_ai_rag_agent_demo",
)


@tool
def search_knowledge_base(query: str) -> str:
    """在少儿 AI 知识库中做语义搜索。

    当学生问关于大语言模型、RAG、提示词、LangChain、温度、创意、
    Embedding 等课程知识时使用。返回最相关的资料片段。
    """
    hits = _vector_store.similarity_search(query, k=2)
    if not hits:
        return "未找到相关资料。"
    lines = [f"- {doc.page_content}" for doc in hits]
    return "\n".join(lines)


query = "什么是 RAG？"
print(f"=== search_knowledge_base: {query} ===")
print(search_knowledge_base.invoke({"query": query}))




"""
Example output:
=== search_knowledge_base: 什么是 RAG？ ===
- RAG先检索资料再回答，像开卷考试。
- LangChain链把提示词、模型、解析器串成流水线。
"""
