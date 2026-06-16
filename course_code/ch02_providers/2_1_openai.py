"""2.1 OpenAI 接入 — ChatOpenAI.

Run: python course_code/ch02_providers/2_1_openai.py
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

print(llm.invoke("介绍下你自己"))




"""
Example response metadata:
content='你好！我是一个人工智能助手，旨在提供信息和帮助解答问题。
我可以处理各种主题，包括科学、历史、技术、文化等。如果你有任何问题或需要帮助的地方，请随时告诉我！'
additional_kwargs={'refusal': None} response_metadata={'token_usage': 
{'completion_tokens': 47, 'prompt_tokens': 11, 
'total_tokens': 58, 'completion_tokens_details': 
{'accepted_prediction_tokens': 0, 'audio_tokens': 0, 
'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 
'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 
'model_provider': 'openai', 'model_name': 'gpt-4o-mini-2024-07-18', 
'system_fingerprint': 'fp_0721cf3e68', 'id': 'chatcmpl-DrJVicZNlrGwuwYWSAaMQmijtuea0', 
'service_tier': 'default', 'finish_reason': 'stop', 'logprobs': None}
id='lc_run--019ecf8f-907f-7a00-83d8-b73f9ee440c6-0' 
tool_calls=[] invalid_tool_calls=[] 
usage_metadata={'input_tokens': 11, 
'output_tokens': 47, 'total_tokens': 58, 
'input_token_details': {'audio': 0, 'cache_read': 0}, 
'output_token_details': {'audio': 0, 'reasoning': 0}}
"""