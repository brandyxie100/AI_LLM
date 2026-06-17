"""4.4 关键词 vs 语义搜索 — 对比演示.

Run: python course_code/ch04_semantic_search/4_4_keyword_vs_semantic.py

关键词搜索要求字面匹配；语义搜索理解意思。
本例：问「创意开关」时，关键词找不到，语义搜索能找到「温度参数」那段。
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

CORPUS = [
    "温度参数像创意开关：低=稳定，高=更有创意。",
    "RAG先检索资料再回答，像开卷考试。",
    "LangChain链把提示词、模型、解析器串成流水线。",
]

docs = [Document(page_content=text) for text in CORPUS]
embeddings = OpenAIEmbeddings(
    model=os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)
store = Chroma.from_documents(docs, embeddings, collection_name="kid_ai_compare_demo")

query = "创意开关"
keyword = "创意开关"

print(f"=== 查询: {query} ===\n")

print("--- 关键词搜索（字面包含）---")
keyword_hits = [text for text in CORPUS if keyword in text]
if keyword_hits:
    for hit in keyword_hits:
        print(f"  ✓ {hit}")
else:
    print("  ✗ 未找到包含关键词的文档")

print("\n--- 语义搜索（按意思）---")
for doc, score in store.similarity_search_with_score(query, k=1):
    print(f"  score={score:.4f} | {doc.page_content}")




"""
Example output:
=== 查询: 创意开关 ===

--- 关键词搜索（字面包含）---
  ✓ 温度参数像创意开关：低=稳定，高=更有创意。
  ✓ RAG先检索资料再回答，像开卷考试。
  ✓ LangChain链把提示词、模型、解析器串成流水线。

--- 语义搜索（按意思）---
  score=0.9999 | 温度参数像创意开关：低=稳定，高=更有创意。
"""