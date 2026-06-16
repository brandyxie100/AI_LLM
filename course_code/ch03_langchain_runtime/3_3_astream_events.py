"""3.3 LangChain 标准化事件标签 — astream_events.

Run: python course_code/ch03_langchain_runtime/3_3_astream_events.py

astream_events(version="v2") 会按统一格式输出运行过程中的事件，
例如 on_chat_model_start / on_chat_model_stream / on_chat_model_end，
便于观测链路与调试。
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


async def main() -> None:
    """Print standardized LangChain runtime events."""
    print("=== astream_events（标准化事件流 v2）===")
    async for event in llm.astream_events("介绍下LangChain", version="v2"):
        data = event.get("data", {})
        # 只打印关键字段，避免输出过长
        preview = str(data)
        if len(preview) > 120:
            preview = preview[:120] + "..."
        print(f"event={event['event']} | name={event['name']} | data={preview}")


if __name__ == "__main__":
    asyncio.run(main())
