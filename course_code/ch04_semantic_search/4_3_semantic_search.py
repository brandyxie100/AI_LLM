"""4.3 语义搜索 — similarity_search_with_score.

Run: python course_code/ch04_semantic_search/4_3_semantic_search.py

用自然语言提问，按「意思」检索最相关的资料块（即使问句里没有相同关键词）。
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
from langchain_text_splitters import RecursiveCharacterTextSplitter  # noqa: E402

docs = [
    Document(page_content="温度参数像创意开关：低=稳定，高=更有创意。"),
    Document(page_content="RAG先检索资料再回答，像开卷考试。"),
    Document(page_content="LangChain链把提示词、模型、解析器串成流水线。"),
]
splits = RecursiveCharacterTextSplitter(chunk_size=80, chunk_overlap=0).split_documents(docs)

embeddings = OpenAIEmbeddings(
    model=os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)
store = Chroma.from_documents(splits, embeddings, collection_name="kid_ai_search_demo")

query = "怎么让AI回答更有创意？"
print(f"=== 语义搜索: {query} ===")
for doc, score in store.similarity_search_with_score(query, k=2):
    print(f"score={score:.4f} | {doc.page_content}")




"""
Example output:
=== 语义搜索: 怎么让AI回答更有创意？ ===
score=0.9999 | 温度参数像创意开关：低=稳定，高=更有创意。
score=0.9999 | RAG先检索资料再回答，像开卷考试。
"""