"""3.2 LangChain 调用事件 — stream 与 batch.

Run: python course_code/ch03_langchain_runtime/3_2_stream_and_batch.py

stream：逐 token/块返回，适合打字机效果。
batch：一次传入多个问题，并行或批量处理。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_openai import ChatOpenAI  # noqa: E402

llm = ChatOpenAI(
    model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0,
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

question = "langchain是什么?"

print("=== stream 事件（逐块输出，用 | 分隔）===")
for chunk in llm.stream(question):
    print(chunk.content + "|", end="", flush=True)
print()

print("\n=== batch 事件（多个问题一次提交）===")
batch_questions = ["langchain作者是谁？", "Langchain的竞品有哪些？"]
batch_results = llm.batch(batch_questions)
for idx, result in enumerate(batch_results, start=1):
    print(f"[{idx}] {batch_questions[idx - 1]}")
    print(result.content)
    print("---")
