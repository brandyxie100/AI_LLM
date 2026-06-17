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
STREAMING_DOC = "https://docs.langchain.com/oss/python/langchain/streaming"
STRUCTURED_OUTPUT_DOC = (
    "https://docs.langchain.com/oss/python/langchain/structured-output"
)
ASTREAM_EVENTS_DOC = "https://python.langchain.com/docs/how_to/streaming/#using-stream-events"
EMBEDDINGS_DOC = "https://docs.langchain.com/oss/python/integrations/text_embedding/openai"
SEMANTIC_SEARCH_DOC = "https://docs.langchain.com/oss/python/langchain/rag"
TOOLS_DOC = "https://docs.langchain.com/oss/python/langchain/tools"
AGENTS_DOC = "https://docs.langchain.com/oss/python/migrate/langchain-v1"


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
    CodeSnippet(
        id="3.0",
        title="LangChain 运行时事件总览",
        chapter="ch03_langchain_runtime",
        lesson_id="lesson-langchain-events",
        source_file="ch03_langchain_runtime/3_0_all_events_overview.py",
        explanation=(
            "汇总 invoke、stream、batch、astream_events 四种调用方式。"
            "与官方示例一致，适合对照理解 LangChain 运行时事件。"
        ),
        doc_links=(
            ("LangChain Learn", LANGCHAIN_LEARN_URL),
            ("Streaming", STREAMING_DOC),
        ),
    ),
    CodeSnippet(
        id="3.1",
        title="invoke — 同步一次性调用",
        chapter="ch03_langchain_runtime",
        lesson_id="lesson-langchain-events",
        source_file="ch03_langchain_runtime/3_1_invoke.py",
        explanation=(
            "invoke 发送一个问题，等待模型完整回答后一次性返回。"
            "最简单、最常用的调用方式。"
        ),
        doc_links=(("Chat Models", OPENAI_CHAT_DOC),),
    ),
    CodeSnippet(
        id="3.2",
        title="stream 与 batch — 流式与批量",
        chapter="ch03_langchain_runtime",
        lesson_id="lesson-langchain-events",
        source_file="ch03_langchain_runtime/3_2_stream_and_batch.py",
        explanation=(
            "stream 逐块返回 token，适合打字机效果；"
            "batch 一次提交多个问题，提高吞吐。"
        ),
        doc_links=(("Streaming", STREAMING_DOC),),
    ),
    CodeSnippet(
        id="3.3",
        title="astream_events — 标准化事件标签",
        chapter="ch03_langchain_runtime",
        lesson_id="lesson-langchain-events",
        source_file="ch03_langchain_runtime/3_3_astream_events.py",
        explanation=(
            "astream_events(version='v2') 输出统一格式的事件流，"
            "如 on_chat_model_start / stream / end，便于观测与调试。"
        ),
        doc_links=(("Stream events", ASTREAM_EVENTS_DOC),),
    ),
    CodeSnippet(
        id="3.4",
        title="structured output — 结构化输出",
        chapter="ch03_langchain_runtime",
        lesson_id="lesson-langchain-events",
        source_file="ch03_langchain_runtime/3_4_structured_output.py",
        explanation=(
            "with_structured_output(PydanticSchema) 让模型直接返回结构化对象，"
            "无需手写 OutputParser 解析自由文本。"
        ),
        doc_links=(("Structured output", STRUCTURED_OUTPUT_DOC),),
    ),
    CodeSnippet(
        id="4.1",
        title="Embeddings — 文字转向量",
        chapter="ch04_semantic_search",
        lesson_id="lesson-semantic-search",
        source_file="ch04_semantic_search/4_1_embeddings.py",
        explanation=(
            "OpenAIEmbeddings 把句子变成固定长度的数字向量。"
            "这是语义搜索的基础：意思相近，向量也相近。"
        ),
        doc_links=(("OpenAI Embeddings", EMBEDDINGS_DOC),),
    ),
    CodeSnippet(
        id="4.2",
        title="文档索引 — 切块 + Chroma",
        chapter="ch04_semantic_search",
        lesson_id="lesson-semantic-search",
        source_file="ch04_semantic_search/4_2_document_index.py",
        explanation=(
            "索引流水线：Document → TextSplitter 切块 → Embeddings → Chroma 存储。"
            "与 LangChain Learn 的 Semantic Search 教程一致。"
        ),
        doc_links=(("RAG / Semantic Search", SEMANTIC_SEARCH_DOC),),
    ),
    CodeSnippet(
        id="4.3",
        title="语义搜索 — similarity_search_with_score",
        chapter="ch04_semantic_search",
        lesson_id="lesson-semantic-search",
        source_file="ch04_semantic_search/4_3_semantic_search.py",
        explanation=(
            "用自然语言提问，按向量相似度返回最相关的文档块及分数。"
        ),
        doc_links=(("RAG tutorial", SEMANTIC_SEARCH_DOC),),
    ),
    CodeSnippet(
        id="4.4",
        title="关键词 vs 语义搜索",
        chapter="ch04_semantic_search",
        lesson_id="lesson-semantic-search",
        source_file="ch04_semantic_search/4_4_keyword_vs_semantic.py",
        explanation=(
            "对比字面匹配与语义匹配：问「更有创意」时，"
            "关键词可能找不到，语义搜索能定位「温度参数」段落。"
        ),
        doc_links=(("LangChain Learn", LANGCHAIN_LEARN_URL),),
    ),
    CodeSnippet(
        id="5.1",
        title="Tool — @tool 装饰器",
        chapter="ch05_rag_agent",
        lesson_id="lesson-rag-agent",
        source_file="ch05_rag_agent/5_1_define_tool.py",
        explanation="用 @tool 把函数包装成模型可调用的工具，并查看工具元数据。",
        doc_links=(("Tools", TOOLS_DOC),),
    ),
    CodeSnippet(
        id="5.2",
        title="Tool — 搜索知识库",
        chapter="ch05_rag_agent",
        lesson_id="lesson-rag-agent",
        source_file="ch05_rag_agent/5_2_search_tool.py",
        explanation="把第六课语义搜索封装成 search_knowledge_base(query) 工具。",
        doc_links=(("Tools", TOOLS_DOC), ("RAG", SEMANTIC_SEARCH_DOC)),
    ),
    CodeSnippet(
        id="5.3",
        title="RAG Agent — create_agent",
        chapter="ch05_rag_agent",
        lesson_id="lesson-rag-agent",
        source_file="ch05_rag_agent/5_3_rag_agent.py",
        explanation="用 create_agent 让模型自己决定直接回答还是调用搜索工具。",
        doc_links=(("LangChain agents", AGENTS_DOC),),
    ),
    CodeSnippet(
        id="5.4",
        title="Agent events — astream_events",
        chapter="ch05_rag_agent",
        lesson_id="lesson-rag-agent",
        source_file="ch05_rag_agent/5_4_agent_events.py",
        explanation=(
            "用 astream_events(version='v2') 观察 on_tool_start / on_tool_end。"
        ),
        doc_links=(("Stream events", ASTREAM_EVENTS_DOC),),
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
