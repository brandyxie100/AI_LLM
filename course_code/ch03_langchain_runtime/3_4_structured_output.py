"""3.4 LangChain 结构化输出 — with_structured_output.

Run: python course_code/ch03_langchain_runtime/3_4_structured_output.py

结构化输出让模型直接返回 Pydantic 对象，而不是自由文本。
程序拿到的是 dict/对象，无需手写 OutputParser 拆字符串。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_openai import ChatOpenAI  # noqa: E402
from pydantic import BaseModel, Field  # noqa: E402


class LangChainIntro(BaseModel):
    """LangChain 简介的结构化 schema。"""

    title: str = Field(description="一句话标题")
    summary: str = Field(description="50字以内的简介")
    key_features: list[str] = Field(description="3个核心特点，每个不超过15字")


llm = ChatOpenAI(
    model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0,
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

structured_llm = llm.with_structured_output(LangChainIntro)
result = structured_llm.invoke("用简单中文介绍 LangChain，适合小学生理解")

print("=== structured output 结果 ===")
print(f"类型: {type(result).__name__}")
print(f"标题: {result.title}")
print(f"简介: {result.summary}")
print("特点:")
for feature in result.key_features:
    print(f"  - {feature}")





"""
Example output:
=== structured output 结果 ===
类型: LangChainIntro
标题: LangChain简介
简介: LangChain是一个帮助计算机理解和生成语言的工具。
特点:
  - 可以帮助计算机更好地理解人类语言。
  - 可以生成有趣的故事和对话。
  - 可以与其他工具一起使用，增强功能。
"""