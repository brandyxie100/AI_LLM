"""1.1 起名大师 — PromptTemplate + ChatOpenAI.

Run from repo root or this folder:
  python course_code/ch01_naming_master/1_1_prompt_and_chat.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_core.prompts import PromptTemplate  # noqa: E402
from langchain_openai import ChatOpenAI  # noqa: E402

llm = ChatOpenAI(
    model=os.environ.get("OPENAI_MODEL", "gpt-4o-mini"),
    temperature=0,
    api_key=_load_env.require_env("OPENAI_API_KEY"),
    base_url=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

prompt = PromptTemplate.from_template(
    "你是一个起名大师,请模仿示例起3个{county}名字,"
    "比如男孩经常被叫做{boy},女孩经常被叫做{girl}"
)

message = prompt.format(county="中国特色的", boy="狗蛋", girl="翠花")
print(message)
print(llm.invoke(message))




"""
Example response metadata:
content='当然可以！以下是三个具有中国特色的名字：
1. 男孩：小虎
2. 女孩：梅花
3. 男孩：大壮
这些名字都带有一定的亲切感和传统色彩。希望你喜欢！' 
additional_kwargs={'refusal': None} 
response_metadata={'token_usage': 
{'completion_tokens': 54, 'prompt_tokens': 46, 'total_tokens': 100, 'completion_tokens_details': 
{'accepted_prediction_tokens': 0, 'audio_tokens': 0, 'reasoning_tokens': 0, 'rejected_prediction_tokens': 0}, 
'prompt_tokens_details': {'audio_tokens': 0, 'cached_tokens': 0}}, 
'model_provider': 'openai', 'model_name': 'gpt-4o-mini-2024-07-18', 
'system_fingerprint': 'fp_0bf706dbd6', 'id': 'chatcmpl-DrJ51KOQbHnYy73ovWrMpzokGWhKP', 
'service_tier': 'default', 'finish_reason': 'stop', 'logprobs': None} 
id='lc_run--019ecf76-4e96-7b53-b025-46b3675f9b8a-0' 
tool_calls=[] invalid_tool_calls=[] 
usage_metadata={'input_tokens': 46, 'output_tokens': 54, 'total_tokens': 100, 
'input_token_details': {'audio': 0, 'cache_read': 0}, 
'output_token_details': {'audio': 0, 'reasoning': 0}}
"""