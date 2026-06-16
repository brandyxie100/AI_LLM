"""Shared kid-safe knowledge corpus for RAG and semantic search."""

# Tuple: (document_id, title, content)
SHARED_KNOWLEDGE_CORPUS: list[tuple[str, str, str]] = [
    (
        "doc-llm-basics",
        "什么是大语言模型",
        "大语言模型就像一个读过很多书的聪明助手。"
        "它通过阅读大量文字来学习语言规律。"
        "当你问它问题时，它会根据学过的知识来回答。"
        "温度参数就像创意开关：温度低回答更稳定，温度高回答更有创意。",
    ),
    (
        "doc-prompt",
        "什么是提示词",
        "提示词就是你给AI的指令或问题。"
        "好的提示词要清楚、具体，最好有例子。"
        "比如：请用三个词描述太阳，就像描述一个温暖的朋友。"
        "提示词越清楚，AI的回答就越符合你的期望。",
    ),
    (
        "doc-rag",
        "什么是RAG",
        "RAG是检索增强生成的缩写。"
        "AI先从知识库中找到相关的资料片段，再基于这些资料来回答。"
        "这样回答更准确，就像开卷考试一样。"
        "步骤是：文档切块、向量化、检索相似内容、生成答案。",
    ),
    (
        "doc-chain",
        "LangChain链",
        "LangChain链是把多个步骤串联起来。"
        "比如：提示词模板 → 大语言模型 → 输出解析器。"
        "每一步的输出是下一步的输入。"
        "链让AI应用像工厂流水线一样有条理。",
    ),
    (
        "doc-temperature",
        "温度与创意",
        "温度参数像创意开关：数值低时回答更稳定，数值高时回答更有创意。",
    ),
    (
        "doc-embedding",
        "Embeddings",
        "Embedding把文字变成向量。意思相近的句子，向量距离更近，可用于语义搜索。",
    ),
]
