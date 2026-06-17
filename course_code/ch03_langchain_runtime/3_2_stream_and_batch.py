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






"""
Example stream output:
=== stream ===
|Lang|Chain| 是|一个|用于|构|建|基|于|语言|模型|的|应用|程序|的|框|架|。|它|提供|了一|系列|工具|和|组件|，|帮助|开发|者|更|容易|地|集|成|和|使用|大型|语言|模型|（|如| Open|AI| 的| GPT| 系|列|）|来|构|建|对|话|系统|、|问|答|系统|、|文本|生成|应用|等|。

|Lang|Chain| 的|主要|特点|包括|：

|1|.| **|模块|化|设计|**|：|Lang|Chain| 提|供|了|多个|模块|，可以|处理|不同|的|任务|，如|文本|生成|、|对|话|管理|、|数据|存|储|等|，|开发|者|可以|根据|需要|选择|和|组合|这些|模块|。

|2|.| **|链|式|调用|**|：|Lang|Chain| |允许|将|多个|操作|串|联|在|一起|，|形成|一个|“|链|”，|使|得|复杂|的|任务|可以|通过|简单|的|配置|来|实现|。

|3|.| **|支持|多|种|语言|模型|**|：|虽然| Lang|Chain| 最|初|是|为| Open|AI| 的|模型|设计|的|，但|它|也|支持|其他|语言|模型|，|提供|了|灵|活|性|。

|4|.| **|集|成|外|部|数据|源|**|：|Lang|Chain| 可以|与|外|部|数据|源|（|如|数据库|、|API| 等|）|集|成|，使|得|生成|的|内容|可以|基|于|实时|数据|。

|5|.| **|易|于|扩|展|**|：|开发|者|可以|根据|自己的|需求|扩|展| Lang|Chain| 的|功能|，|添加|自|定义|的|组件|和|逻|辑|。

|总|的|来说|，|Lang|Chain| 是|一个|强|大的|工具|，|旨|在|简|化|和|加|速|基|于|语言|模型|的|应用|程序|的|开发|过程|。|||

=== batch ===
LangChain 的作者是 Harrison Chase。他创建了这个库，以帮助开发者更方便地构建与语言模型相关的应用程序。LangChain 提供了一系列工具和模块，旨在简化与语言模型的交互和集成。
---
Langchain 是一个用于构建基于语言模型的应用程序的框架，主要用于处理自然语言处理（NLP）任务。它的竞品包括但不限于以下几种：

1. **Haystack**：一个用于构建搜索和问答系统的框架，支持多种后端和模型。

2. **Rasa**：一个开源的对话式AI框架，专注于构建聊天机器人和对话系统。

3. **Hugging Face Transformers**：虽然主要是一个模型库，但它也提供了一些工具和功能，可以用于构建基于语言模型的应用。

4. **OpenAI API**：提供直接访问GPT等语言模型的API，适合快速构建应用。

5. **Dialogflow**：Google 提供的对话式AI平台，适合构建聊天机器人和语音助手。

6. **Microsoft Bot Framework**：一个全面的框架，用于构建和连接智能机器人。

7. **Botpress**：一个开源的聊天机器人框架，支持多种集成和自定义。

这些竞品各有特点，适用于不同的应用场景和需求。选择合适的工具通常取决于具体的项目要求和团队的技术栈。
---
"""