"""1.3 起名大师 — full chain with OpenAI instruct model + parser.

Run: python course_code/ch01_naming_master/1_3_full_chain.py
"""

import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import _load_env  # noqa: E402

_load_env.load_course_env()

import os  # noqa: E402

from langchain_core.output_parsers import BaseOutputParser  # noqa: E402
from langchain_core.prompts import PromptTemplate  # noqa: E402
from langchain_openai import OpenAI  # noqa: E402


class CommaSeparatedListOutputParser(BaseOutputParser):
    """Parse the output of an LLM call to a comma-separated list."""

    def parse(self, text: str) -> list[str]:
        """Parse the output of an LLM call."""
        print(text)
        return text.strip().split(",")


llm = OpenAI(
    model=os.environ.get("OPENAI_INSTRUCT_MODEL", "gpt-3.5-turbo-instruct"),
    temperature=0,
    openai_api_key=_load_env.require_env("OPENAI_API_KEY"),
    openai_api_base=os.environ.get("OPENAI_API_BASE", "https://api.openai.com/v1"),
)

prompt = PromptTemplate.from_template(
    "你是一个起名大师,请模仿示例起3个具有{county}特色的名字,"
    "示例：男孩常用名{boy},女孩常用名{girl}。"
    "请返回以逗号分隔的列表形式。仅返回逗号分隔的列表，不要返回其他内容。"
)

message = prompt.format(county="美国男孩", boy="sam", girl="lucy")
print(message)
raw = llm.invoke(message)
names = CommaSeparatedListOutputParser().parse(raw)
print(names)




"""
Example output:
jack, michael, jason
['jack', ' michael', ' jason']
"""