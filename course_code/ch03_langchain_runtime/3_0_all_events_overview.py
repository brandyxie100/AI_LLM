"""3.0 LangChain 运行时事件总览 — invoke / stream / batch / astream_events.

Run: python course_code/ch03_langchain_runtime/3_0_all_events_overview.py

本文件汇总第四课核心调用方式，与官方示例一致，便于对照学习。
"""

import asyncio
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


def demo_invoke() -> None:
    """同步 invoke：一次性返回完整回答。"""
    print("=== invoke ===")
    print(llm.invoke(question).content)


def demo_stream() -> None:
    """stream：逐块流式输出。"""
    print("\n=== stream ===")
    for chunk in llm.stream(question):
        print(chunk.content + "|", end="", flush=True)
    print()


def demo_batch() -> None:
    """batch：批量处理多个输入。"""
    print("\n=== batch ===")
    for item in llm.batch(["langchain作者是谁？", "Langchain的竞品有哪些？"]):
        print(item.content)
        print("---")


async def demo_astream_events() -> None:
    """astream_events：标准化事件标签流（v2）。"""
    print("\n=== astream_events (v2) ===")
    async for event in llm.astream_events("介绍下LangChain", version="v2"):
        data_preview = str(event.get("data", ""))
        if len(data_preview) > 80:
            data_preview = data_preview[:80] + "..."
        print(f"event={event['event']} | name={event['name']} | data={data_preview}")


async def main() -> None:
    """Run all invocation demos."""
    demo_invoke()
    demo_stream()
    demo_batch()
    await demo_astream_events()


if __name__ == "__main__":
    asyncio.run(main())
