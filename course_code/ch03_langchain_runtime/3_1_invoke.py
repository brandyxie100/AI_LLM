"""3.1 LangChain 调用事件 — invoke（同步一次性返回）.

Run: python course_code/ch03_langchain_runtime/3_1_invoke.py

invoke 是最基础的调用方式：发送一个问题，等待模型完整回答后一次性返回 AIMessage。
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
response = llm.invoke(question)

print("=== invoke 结果 ===")
print(response.content)
