"""4.1 Embeddings — 把文字变成向量.

Run: python course_code/ch04_semantic_search/4_1_embeddings.py

Embedding 模型把一句话变成一串数字（向量）。
意思相近的句子，向量也相近——这是语义搜索的基础。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_openai import OpenAIEmbeddings  # noqa: E402

embeddings = OpenAIEmbeddings(
    model=os.environ.get("OPENAI_EMBEDDING_MODEL", "text-embedding-3-small"),
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

text_a = "太阳是温暖的"
text_b = "月亮在夜晚发光"
text_c = "太阳是温暖的"

vec_a = embeddings.embed_query(text_a)
vec_b = embeddings.embed_query(text_b)
vec_c = embeddings.embed_query(text_c)

print("=== Embedding 演示 ===")
print(f"「{text_a}」→ 向量长度 {len(vec_a)}，前 5 维: {vec_a[:5]}")
print(f"「{text_b}」→ 向量长度 {len(vec_b)}，前 5 维: {vec_b[:5]}")
print()
print("相同句子的向量长度一致:", len(vec_a) == len(vec_c))
print("不同句子的向量数值不同:", vec_a[:3] != vec_b[:3])




"""
Example output:
=== Embedding 演示 ===
「太阳是温暖的」→ 向量长度 1536，前 5 维: [0.0001723766326904297, -0.004566192626953125, -0.031646728515625, 0.037078857421875, 0.055694580078125]
「月亮在夜晚发光」→ 向量长度 1536，前 5 维: [-0.0049285888671875, 0.002628326416015625, -0.00653839111328125, -0.00740814208984375, 0.01151275634765625]

相同句子的向量长度一致: True
不同句子的向量数值不同: True
"""

