"""4.2 文档索引 — 切块 + Embedding + Chroma.

Run: python course_code/ch04_semantic_search/4_2_document_index.py

索引流水线：Document → TextSplitter 切块 → Embeddings → VectorStore 存储。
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

splitter = RecursiveCharacterTextSplitter(chunk_size=80, chunk_overlap=0)
splits = splitter.split_documents(docs)

embeddings = OpenAIEmbeddings(
    model=os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

store = Chroma.from_documents(
    documents=splits,
    embedding=embeddings,
    collection_name="kid_ai_semantic_demo",
)

print("=== 索引完成 ===")
print(f"原始文档数: {len(docs)}")
print(f"切块数: {len(splits)}")
print(f"向量库集合: kid_ai_semantic_demo")
print("切块预览:")
for idx, split in enumerate(splits, start=1):
    print(f"  [{idx}] {split.page_content}")




"""
Example output:
=== 索引完成 ===
原始文档数: 3
切块数: 6
向量库集合: kid_ai_semantic_demo
切块预览:
  [1] 温度参数像创意开关：低=稳定，高=更有创意。
  [2] RAG先检索资料再回答，像开卷考试。
  [3] LangChain链把提示词、模型、解析器串成流水线。
"""