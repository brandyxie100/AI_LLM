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






"""
Example response metadata:
=== invoke ===
LangChain 是一个用于构建基于语言模型的应用程序的框架。它提供了一系列工具和组件，帮助开发者更容易地集成和使用大型语言模型（如 OpenAI 的 GPT 系列）来构建对话系统、问答系统、文本生成应用等。

LangChain 的主要特点包括：

1. **模块化设计**：LangChain 提供了多个模块，可以处理不同的任务，如文本生成、对话管理、数据存储等，开发者可以根据需要选择和组合这些模块。

2. **链式调用**：LangChain 允许将多个操作串联在一起，形成一个“链”，使得复杂的任务可以通过简单的配置来实现。

3. **支持多种语言模型**：虽然 LangChain 最初是为 OpenAI 的模型设计的，但它也支持其他语言模型，提供了灵活性。

4. **集成外部数据源**：LangChain 可以与外部数据源（如数据库、API 等）集成，使得生成的内容可以基于实时数据。

5. **易于扩展**：开发者可以根据自己的需求扩展 LangChain 的功能，添加自定义的组件和逻辑。

总的来说，LangChain 是一个强大的工具，旨在简化和加速基于语言模型的应用程序的开发过程。
"""