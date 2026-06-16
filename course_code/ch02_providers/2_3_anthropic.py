"""2.3 Anthropic 接入 — ChatAnthropic.

Run: python course_code/ch02_providers/2_3_anthropic.py

Requires: pip install langchain-anthropic
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_anthropic import ChatAnthropic  # noqa: E402

model = ChatAnthropic(
    model=os.environ.get("ANTHROPIC_MODEL", "claude-sonnet-4-6"),
    api_key=_load_env.require_env("ANTHROPIC_API_KEY"),
    # Official API host only
    base_url=_load_env.normalize_anthropic_base_url(),
)

print(model.invoke("介绍下自己"))




"""
Example response metadata:
content='# 你好！我是 Claude 👋
我是由 **Anthropic** 公司开发的 AI 助手。
---
## 我能做什么？
# | 能力领域 | 具体示例 |
# |---------|---------|
# | 💬 **对话交流** | 回答问题、闲聊、提供建议 |
# | ✍️ **写作创作** | 文章、故事、诗歌、文案 |
# | 🧠 **分析思考** | 逻辑推理、问题分析、决策支持 |
# | 💻 **编程开发** | 代码编写、调试、技术解答 |
# | 📚 **学习辅助** | 知识讲解、翻译、总结归纳 |
# | 🎯 **任务处理** | 规划、整理、头脑风暴 |
# ---
# ## 我的特点
# - 🔍 **诚实** — 不确定的事情会直接说不知道
# - 🤝 **友好** — 耐心、无评判地与你交流
# - ⚡ **高效** — 尽力给出清晰、有用的回答
# - 🔒 **有边界** — 不做有害或违法的事情
# ---
# ## 我的局限
# - 知识有截止日期，不了解最新实时信息
# - 无法访问网络或操作外部系统
# - 可能会犯错，重要信息建议核实
# ---
# **有什么我可以帮你的吗？😊**' 
# additional_kwargs={} response_metadata={'id': 'msg_018u1snXzUam6zfa6eqkjG7U', 
# 'container': None, 'model': 'claude-sonnet-4-6',
# 'stop_details': None, 'stop_reason': 'end_turn', 
# 'stop_sequence': None, 'usage': {'cache_creation': 
# {'ephemeral_1h_input_tokens': 0, 'ephemeral_5m_input_tokens': 0}, 
# 'cache_creation_input_tokens': 0, 'cache_read_input_tokens': 0,
# 'inference_geo': 'global', 'input_tokens': 14, 
# 'output_tokens': 447, 'output_tokens_details': None, 
# 'server_tool_use': None, 'service_tier': 'standard'}, 
# 'model_name': 'claude-sonnet-4-6', 'model_provider': 'anthropic'} 
# id='lc_run--019ecfa6-2382-7dd3-91b9-3debe440a7e2-0' 
# tool_calls=[] invalid_tool_calls=[] 
# usage_metadata={'input_tokens': 14, 'output_tokens': 447, 
# 'total_tokens': 461, 'input_token_details': {'cache_read': 0, 
# 'cache_creation': 0, 'ephemeral_5m_input_tokens': 0, 
# 'ephemeral_1h_input_tokens': 0}}
# """