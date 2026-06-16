"""Registry of course reference code snippets for coder track students."""

from dataclasses import dataclass
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[4]
COURSE_CODE_DIR = REPO_ROOT / "course_code"

LANGCHAIN_LEARN_URL = "https://docs.langchain.com/oss/python/learn"
PROMPT_TEMPLATE_DOC = "https://docs.langchain.com/oss/python/langchain/prompts"
OUTPUT_PARSER_DOC = "https://docs.langchain.com/oss/python/langchain/output_parsers"
OPENAI_CHAT_DOC = "https://docs.langchain.com/oss/python/integrations/chat/openai"
DEEPSEEK_DOC = "https://docs.langchain.com/oss/python/integrations/chat/deepseek"
ANTHROPIC_DOC = "https://docs.langchain.com/oss/python/integrations/chat/anthropic"


@dataclass(frozen=True)
class CodeSnippet:
    """Reference code snippet metadata and source."""

    id: str
    title: str
    chapter: str
    lesson_id: str
    source_file: str
    explanation: str
    doc_links: tuple[tuple[str, str], ...]
    language: str = "python"

    @property
    def code(self) -> str:
        """Load snippet source from course_code directory."""
        path = COURSE_CODE_DIR / self.source_file
        return path.read_text(encoding="utf-8")


SNIPPETS: tuple[CodeSnippet, ...] = (
    CodeSnippet(
        id="1.1",
        title="起名大师 — PromptTemplate + ChatOpenAI",
        chapter="ch01_naming_master",
        lesson_id="lesson-naming-master",
        source_file="ch01_naming_master/1_1_prompt_and_chat.py",
        explanation=(
            "用 PromptTemplate 把变量填进提示词，再交给 ChatOpenAI 生成名字。"
            "这是 LangChain 最基础的「模板 + 模型」两步。"
        ),
        doc_links=(
            ("LangChain Learn", LANGCHAIN_LEARN_URL),
            ("PromptTemplate", PROMPT_TEMPLATE_DOC),
            ("ChatOpenAI", OPENAI_CHAT_DOC),
        ),
    ),
    CodeSnippet(
        id="1.2",
        title="起名大师 — 自定义 OutputParser",
        chapter="ch01_naming_master",
        lesson_id="lesson-naming-master",
        source_file="ch01_naming_master/1_2_output_parser.py",
        explanation=(
            "继承 BaseOutputParser，把模型返回的字符串拆成 Python 列表。"
            "输出解析器让 LLM 的文本变成程序能用的数据结构。"
        ),
        doc_links=(
            ("Output parsers", OUTPUT_PARSER_DOC),
            ("LangChain Learn", LANGCHAIN_LEARN_URL),
        ),
    ),
    CodeSnippet(
        id="1.3",
        title="起名大师 — 完整链（Instruct + Parser）",
        chapter="ch01_naming_master",
        lesson_id="lesson-naming-master",
        source_file="ch01_naming_master/1_3_full_chain.py",
        explanation=(
            "把 PromptTemplate、OpenAI 补全模型和解析器串成完整流程。"
            "注意 prompt 里要求「仅返回逗号分隔列表」，帮助模型输出可解析格式。"
        ),
        doc_links=(
            ("PromptTemplate", PROMPT_TEMPLATE_DOC),
            ("Output parsers", OUTPUT_PARSER_DOC),
        ),
    ),
    CodeSnippet(
        id="1.0",
        title="LLM 入门 — 第一次调用 ChatOpenAI",
        chapter="ch01_naming_master",
        lesson_id="lesson-llm-basics",
        source_file="ch02_providers/2_1_openai.py",
        explanation=(
            "大语言模型就像「读过很多书的助手」。先用最简单的 invoke 问一句话，"
            "理解模型输入/输出。官方 Learn 指南从这里开始讲 Chat Models。"
        ),
        doc_links=(
            ("LangChain Learn", LANGCHAIN_LEARN_URL),
            ("ChatOpenAI", OPENAI_CHAT_DOC),
        ),
    ),
    CodeSnippet(
        id="2.1",
        title="OpenAI 接入",
        chapter="ch02_providers",
        lesson_id="lesson-llm-providers",
        source_file="ch02_providers/2_1_openai.py",
        explanation=(
            "langchain_openai.ChatOpenAI 是 OpenAI 聊天模型的标准入口。"
            "通过环境变量配置 API Key 和 Base URL，便于本地与云端切换。"
        ),
        doc_links=(("ChatOpenAI 集成", OPENAI_CHAT_DOC),),
    ),
    CodeSnippet(
        id="2.2",
        title="DeepSeek 接入",
        chapter="ch02_providers",
        lesson_id="lesson-llm-providers",
        source_file="ch02_providers/2_2_deepseek.py",
        explanation=(
            "ChatDeepSeek 用法与 ChatOpenAI 类似，只需换模型名和 DeepSeek 的 API 配置。"
            "适合体验不同厂商的推理模型（如 DeepSeek-R1）。"
        ),
        doc_links=(("DeepSeek 集成", DEEPSEEK_DOC),),
    ),
    CodeSnippet(
        id="2.3",
        title="Anthropic 接入",
        chapter="ch02_providers",
        lesson_id="lesson-llm-providers",
        source_file="ch02_providers/2_3_anthropic.py",
        explanation=(
            "ChatAnthropic 连接 Claude 系列模型。LangChain 统一了 invoke 接口，"
            "换提供商时主要改构造参数，业务代码几乎不变。"
        ),
        doc_links=(("Anthropic 集成", ANTHROPIC_DOC),),
    ),
)


def list_snippets_for_lesson(lesson_id: str) -> list[CodeSnippet]:
    """Return snippets attached to a lesson, sorted by id."""
    matched = [s for s in SNIPPETS if s.lesson_id == lesson_id]
    return sorted(matched, key=lambda s: s.id)


def list_all_snippets() -> list[CodeSnippet]:
    """Return all registered snippets."""
    return sorted(SNIPPETS, key=lambda s: (s.chapter, s.id))


def get_snippet(snippet_id: str) -> CodeSnippet | None:
    """Return one snippet by id."""
    for snippet in SNIPPETS:
        if snippet.id == snippet_id:
            return snippet
    return None
