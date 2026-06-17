"""Static course catalog for MVP."""

from app.domain.content.entities import Course, Exercise, Lesson
from app.domain.shared import GameType, LessonModule

DEMO_COURSE_ID = "course-langchain-kids-001"


def get_demo_course(tenant_id: str) -> Course:
    """Return seeded course content for MVP."""
    return Course(
        id=DEMO_COURSE_ID,
        tenant_id=tenant_id,
        title="小小AI探险家",
        description="用游戏和动画学习大语言模型、LangChain和RAG！",
        lessons=[
            Lesson(
                id="lesson-llm-basics",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.LLM_BASICS,
                title="第一课：认识AI小助手",
                summary="了解大语言模型是什么，温度参数像创意开关。",
                order_index=1,
                exercises=[
                    Exercise(
                        id="ex-prompt-detective",
                        title="提示词侦探",
                        description="选出更好的提示词，让AI给出更棒的回答！",
                        game_type=GameType.PROMPT_DETECTIVE,
                        config={
                            "code_snippet_ids": ["1.0"],
                            "rounds": [
                                {
                                    "prompt_a": "写点东西",
                                    "prompt_b": (
                                        "请用三个词描述太阳，像描述一个温暖的朋友"
                                    ),
                                    "correct": "b",
                                    "explanation": "清楚的提示词有具体要求和例子！",
                                },
                                {
                                    "prompt_a": "告诉我关于狗的一切",
                                    "prompt_b": "请用一句话介绍金毛犬为什么适合当朋友",
                                    "correct": "b",
                                    "explanation": "具体的问题更容易得到有用的回答！",
                                },
                            ]
                        },
                    ),
                ],
            ),
            Lesson(
                id="lesson-naming-master",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.LANGCHAIN_CORE,
                title="第二课：起名大师 2.0",
                summary="学习 PromptTemplate → LLM → OutputParser 的 LangChain 链。",
                order_index=2,
                exercises=[
                    Exercise(
                        id="ex-naming-master",
                        title="起名大师互动",
                        description="输入国家和示例名字，看LangChain链如何工作！",
                        config={
                            "code_snippet_ids": ["1.1", "1.2", "1.3"],
                            "defaults": {
                                "country": "中国",
                                "boy": "狗蛋",
                                "girl": "翠花",
                            }
                        },
                    ),
                    Exercise(
                        id="ex-parser-fixit",
                        title="解析器修修乐",
                        description="把乱糟糟的AI输出修成整齐的列表！",
                        game_type=GameType.OUTPUT_PARSER_FIXIT,
                        config={
                            "code_snippet_ids": ["1.2"],
                            "broken_outputs": [
                                "有个小朋友叫小明, 他有个朋友叫小红, 还有个朋友叫小华",
                                "名字：星星，月亮，太阳，云朵，彩虹，星星，月亮，太阳，云朵，彩虹",
                            ],
                            "expected_names_rounds": [
                                ["小明", "小红", "小华"],
                                ["星星", "月亮", "太阳", "云朵", "彩虹"],
                            ],
                        },
                    ),
                ],
            ),
            Lesson(
                id="lesson-intro-rag",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.INTRO_RAG,
                title="第三课：RAG 寻宝记 — 先理解「开卷考试」",
                summary=(
                    "先检索再回答：看 AI 用了哪些资料当证据。"
                    "检索与第六课语义搜索共用同一引擎；"
                    "第六课会深入讲解 Embeddings 与关键词对比。"
                ),
                order_index=3,
                exercises=[
                    Exercise(
                        id="ex-rag-playground",
                        title="RAG 问答实验室",
                        description="提问并查看AI找到了哪些资料片段！",
                        config={
                            "sample_questions": [
                                "什么是大语言模型？",
                                "RAG是什么意思？",
                                "LangChain链有哪些步骤？",
                            ]
                        },
                    ),
                    Exercise(
                        id="ex-treasure-hunt",
                        title="检索寻宝游戏",
                        description="从多个资料片段中找出最相关的那一个！",
                        game_type=GameType.RETRIEVER_TREASURE_HUNT,
                        config={
                            "rounds": [
                                {
                                    "question": "什么是RAG？",
                                    "chunks": [
                                        "RAG是检索增强生成，先找资料再回答。",
                                        "今天天气很好，适合出去玩耍。",
                                        "苹果是一种水果，富含维生素。",
                                    ],
                                    "correct_index": 0,
                                },
                                {
                                    "question": "提示词有什么用？",
                                    "chunks": [
                                        "足球是一项受欢迎的运动。",
                                        "提示词是给AI的指令，越清楚越好。",
                                        "月亮在晚上发光。",
                                    ],
                                    "correct_index": 1,
                                },
                            ]
                        },
                    ),
                ],
            ),
            Lesson(
                id="lesson-llm-providers",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.LLM_PROVIDERS,
                title="第四课：多模型接入",
                summary="学习 OpenAI、DeepSeek、Anthropic 的 LangChain 接入方式。",
                order_index=4,
                exercises=[
                    Exercise(
                        id="ex-openai-connect",
                        title="2.1 OpenAI 接入",
                        description=(
                            "用 ChatOpenAI 连接 OpenAI 模型，一行 invoke 即可对话。"
                        ),
                        config={"code_snippet_ids": ["2.1"]},
                    ),
                    Exercise(
                        id="ex-deepseek-connect",
                        title="2.2 DeepSeek 接入",
                        description="用 ChatDeepSeek 体验国产推理模型。",
                        config={"code_snippet_ids": ["2.2"]},
                    ),
                    Exercise(
                        id="ex-anthropic-connect",
                        title="2.3 Anthropic 接入",
                        description="用 ChatAnthropic 连接 Claude 模型。",
                        config={"code_snippet_ids": ["2.3"]},
                    ),
                ],
            ),
            Lesson(
                id="lesson-langchain-events",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.LANGCHAIN_RUNTIME,
                title="第五课：事件标签与结构化输出",
                summary=(
                    "学习 invoke / stream / batch / astream_events 四种调用方式，"
                    "以及 with_structured_output 结构化输出。"
                ),
                order_index=5,
                exercises=[
                    Exercise(
                        id="ex-events-lab",
                        title="LangChain 运行时实验室",
                        description=(
                            "在浏览器中体验 invoke、stream、batch、"
                            "astream_events 与 structured output。"
                        ),
                        config={
                            "code_snippet_ids": ["3.0", "3.1", "3.2", "3.3", "3.4"],
                            "default_question": "langchain是什么?",
                        },
                    ),
                    Exercise(
                        id="ex-invoke-demo",
                        title="3.1 invoke 同步调用",
                        description="一次性返回完整回答，最基础的调用方式。",
                        config={"code_snippet_ids": ["3.1"]},
                    ),
                    Exercise(
                        id="ex-stream-batch-demo",
                        title="3.2 stream 与 batch",
                        description="流式逐块输出 vs 批量处理多个问题。",
                        config={"code_snippet_ids": ["3.2"]},
                    ),
                    Exercise(
                        id="ex-astream-events-demo",
                        title="3.3 标准化事件标签",
                        description="astream_events(v2) 观测 on_chat_model_* 事件流。",
                        config={"code_snippet_ids": ["3.3"]},
                    ),
                    Exercise(
                        id="ex-structured-output-demo",
                        title="3.4 结构化输出",
                        description="with_structured_output 直接得到 Pydantic 对象。",
                        config={"code_snippet_ids": ["3.4"]},
                    ),
                ],
            ),
            Lesson(
                id="lesson-semantic-search",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.SEMANTIC_SEARCH,
                title="第六课：语义搜索 — 按「意思」找资料",
                summary=(
                    "学习 Embeddings 把文字变成向量，对比关键词与语义检索。"
                    "第三课 RAG 的检索步骤与本课共用引擎；"
                    "这里深入理解「相似度」如何计算。"
                ),
                order_index=6,
                exercises=[
                    Exercise(
                        id="ex-semantic-search-lab",
                        title="语义搜索实验室",
                        description=(
                            "并排对比关键词搜索与语义搜索，"
                            "理解「按意思找资料」与字面匹配的区别。"
                        ),
                        config={
                            "code_snippet_ids": ["4.1", "4.2", "4.3", "4.4"],
                            "default_query": "怎么让AI回答更有创意？",
                        },
                    ),
                    Exercise(
                        id="ex-embeddings-demo",
                        title="4.1 Embeddings 向量化",
                        description="OpenAIEmbeddings 把文本变成数字向量。",
                        config={"code_snippet_ids": ["4.1"]},
                    ),
                    Exercise(
                        id="ex-index-demo",
                        title="4.2 文档索引",
                        description="切块 + Embedding + Chroma 索引流水线。",
                        config={"code_snippet_ids": ["4.2"]},
                    ),
                    Exercise(
                        id="ex-semantic-demo",
                        title="4.3 语义搜索",
                        description="similarity_search_with_score 按相似度检索。",
                        config={"code_snippet_ids": ["4.3"]},
                    ),
                    Exercise(
                        id="ex-compare-demo",
                        title="4.4 关键词对比",
                        description="同一问题，两种搜索方式的结果差异。",
                        config={"code_snippet_ids": ["4.4"]},
                    ),
                ],
            ),
            Lesson(
                id="lesson-rag-agent",
                course_id=DEMO_COURSE_ID,
                module=LessonModule.RAG_AGENT,
                title="第七课：RAG Agent — AI 自己决定要不要查资料",
                summary=(
                    "把第六课语义搜索封装成 Tool，用 create_agent 让模型选择"
                    "「直接答」或「先搜再答」。"
                    "本课重点是『决策』而不是固定流水线。"
                ),
                order_index=7,
                exercises=[
                    Exercise(
                        id="ex-rag-agent-lab",
                        title="RAG Agent 实验室",
                        description="聊天并观察 tool 调用：问候直答，知识题先查资料。",
                        config={"code_snippet_ids": ["5.1", "5.2", "5.3", "5.4"]},
                    ),
                    Exercise(
                        id="ex-tool-demo",
                        title="5.1 定义 Tool",
                        description="@tool 把函数变成模型可调用的工具。",
                        config={"code_snippet_ids": ["5.1"]},
                    ),
                    Exercise(
                        id="ex-search-tool-demo",
                        title="5.2 搜索 Tool",
                        description="把语义搜索封装成 search_knowledge_base(query)。",
                        config={"code_snippet_ids": ["5.2"]},
                    ),
                    Exercise(
                        id="ex-create-agent-demo",
                        title="5.3 create_agent",
                        description="模型自己决定：直接回答 or 调用工具。",
                        config={"code_snippet_ids": ["5.3"]},
                    ),
                    Exercise(
                        id="ex-agent-events-demo",
                        title="5.4 Agent 事件流",
                        description=(
                            "用 astream_events 观察 on_tool_start / on_tool_end。"
                        ),
                        config={"code_snippet_ids": ["5.4"]},
                    ),
                ],
            ),
        ],
    )


def list_lessons(tenant_id: str) -> list[Lesson]:
    """List all lessons for tenant."""
    course = get_demo_course(tenant_id)
    return sorted(course.lessons, key=lambda lesson: lesson.order_index)


def get_lesson(tenant_id: str, lesson_id: str) -> Lesson | None:
    """Get lesson by id."""
    for lesson in list_lessons(tenant_id):
        if lesson.id == lesson_id:
            return lesson
    return None
