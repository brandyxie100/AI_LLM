"""2.2 DeepSeek 接入 — ChatDeepSeek.

Run: python course_code/ch02_providers/2_2_deepseek.py

Requires: pip install langchain-deepseek
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_deepseek import ChatDeepSeek  # noqa: E402

llm = ChatDeepSeek(
    model_name=os.environ.get("DEEPSEEK_MODEL", "deepseek-reasoner"),
    temperature=0,
    api_key=_load_env.require_env("DEEPSEEK_API_KEY"),
    api_base=os.environ.get("DEEPSEEK_API_BASE", "https://api.deepseek.com/v1"),
)

print(llm.invoke("介绍下自己"))



"""
Example response metadata:
content='你好呀！👋 我是**DeepSeek**，很高兴认识你！\n
让我给自己做个简单介绍：\n
**我是谁？**
- 由**深度求索公司**创造的AI助手
- 是DeepSeek最新版本模型
**我能做什么？**
- 💬 **聊天对话**：回答问题、闲聊、提供建议
- 📝 **文字处理**：写作、翻译、总结、改写
- 📚 **知识问答**：覆盖广泛领域（知识截止2025年5月）
- 📎 **文件处理**：支持上传图片、PDF、Word、Excel、PPT、TXT等文件，从中提取文字信息
- 🔗 **链接阅读**：可以读取网页链接内容
- 🌐 **联网搜索**：需要你在Web/App手动开启联网搜索功能
- 🎤 **语音输入**：App端支持语音交互
**我的特点：**
- ✅ **完全免费**：无任何收费计划
- 🚀 **超长上下文**：1M token容量，可以一次性处理《三体》三部曲这样的长篇内容
- 📱 **多端使用**：Web版和App版都可使用
**小提示：**
- 我是纯文本模型，不能直接“看”图片，但可以读取图片中的文字
- 如果需要最新信息，记得开启联网搜索哦
有什么我可以帮你的吗？无论是学习、工作还是生活问题，尽管问我！😊' 
additional_kwargs={'refusal': None, 'reasoning_content': '好的，用户让我介绍下自己。这是一个简单的自我介绍请求。我需要清晰、有条理地说明我的身份、核心能力和特点，让用户快速了解我能做什么、有什么限制。\n
嗯，用户可能刚接触我，想确认我的功能范围、是否免费、能处理哪些任务。深层需求可能是想评估我是否值得信任，能否解决ta的具体问题，比如文件处理、长文本支持或者实时信息查询。\n
想到了用热情友好的语气开头，直接表明身份和创造者。然后分块介绍核心特点：免费、长上下文、文件处理、联网搜索、App功能、语音输入和知识截止日期。最后可以提一下特别之处，比如视觉能力和推理能力，并主动询问是否需要帮助，邀请用户提出具体需求。这样结构清晰，信息全面，能覆盖用户可能的疑问。\n
需要避免过于技术化的描述，保持平实易懂。用表情符号增加亲和力，但别过度。整体保持流畅自然，就像面对面聊天一样。'} 
response_metadata={'token_usage': 
{'completion_tokens': 505, 'prompt_tokens': 7, 'total_tokens': 512, 
'completion_tokens_details': {'accepted_prediction_tokens': None, 'audio_tokens': None, 'reasoning_tokens': 200, 'rejected_prediction_tokens': None}, 
'prompt_tokens_details': {'audio_tokens': None, 'cached_tokens': 0},
'prompt_cache_hit_tokens': 0, 'prompt_cache_miss_tokens': 7}, 
'model_provider': 'deepseek', 'model_name': 'deepseek-v4-flash', 'system_fingerprint': 
'fp_8b330d02d0_prod0820_fp8_kvcache_20260402', 
'id': 'f7e33579-60d7-4961-bc42-6d9b64cf4696', 'finish_reason': 'stop', 
'logprobs': None} id='lc_run--019ecf07-3d91-7420-a232-2be6d984414e-0' tool_calls=[] 
invalid_tool_calls=[] usage_metadata={'input_tokens': 7, 'output_tokens': 505,
'total_tokens': 512, 'input_token_details': {'cache_read': 0}, 'output_token_details': {'reasoning': 200}}
"""