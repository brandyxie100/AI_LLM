"""5.1 定义 Tool — @tool 装饰器.

Run: python course_code/ch05_rag_agent/5_1_define_tool.py

Tool 把普通函数变成模型可调用的「工具」。
函数的 docstring 会告诉模型：这个工具是干什么的、什么时候该用。
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

from langchain.tools import tool  # noqa: E402


@tool
def greet_student(name: str) -> str:
    """向学生问好。当用户只是打招呼或自我介绍时使用，不需要查资料。"""
    return f"你好，{name}！欢迎来小小AI探险家课堂 🌟"


@tool
def count_words(text: str) -> str:
    """统计一段中文或英文里有多少个字/词。当用户问「有几个字」时使用。"""
    return f"大约 {len(text.strip())} 个字符"


print("=== Tool 元数据（模型能「看到」的描述）===")
for fn in (greet_student, count_words):
    print(f"name={fn.name}")
    print(f"description={fn.description[:60]}...")
    print()

print("=== 直接调用 Tool（不经过 Agent）===")
print(greet_student.invoke({"name": "小明"}))
print(count_words.invoke({"text": "LangChain真有趣"}))




"""
Example output:
=== Tool 元数据（模型能「看到」的描述）===
name=greet_student
description=向学生问好。当用户只是打招呼或自我介绍时使用，不需要查资料。...

name=count_words
description=统计一段中文或英文里有多少个字/词。当用户问「有几个字」时使用。...

=== 直接调用 Tool（不经过 Agent）===
你好，小明！欢迎来小小AI探险家课堂 🌟
大约 12 个字符
"""
