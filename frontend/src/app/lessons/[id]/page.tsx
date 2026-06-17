'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { useParams } from 'next/navigation';

import { CodeReferenceList } from '@/components/CodeReferencePanel';
import { EventsLab } from '@/components/EventsLab';
import { NamingMasterLab } from '@/components/NamingMasterLab';
import { ParserFixItGame } from '@/components/ParserFixItGame';
import { PromptDetectiveGame } from '@/components/PromptDetectiveGame';
import { RagAgentLab } from '@/components/RagAgentLab';
import { RagPlayground } from '@/components/RagPlayground';
import { RetrieverTreasureHunt } from '@/components/RetrieverTreasureHunt';
import { SemanticSearchLab } from '@/components/SemanticSearchLab';
import { fetchLesson, submitAttempt, type Lesson } from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

const SNIPPET_RUN_PATH: Record<string, string> = {
  '2.1': 'ch02_providers/2_1_openai.py',
  '2.2': 'ch02_providers/2_2_deepseek.py',
  '2.3': 'ch02_providers/2_3_anthropic.py',
  '3.0': 'ch03_langchain_runtime/3_0_all_events_overview.py',
  '3.1': 'ch03_langchain_runtime/3_1_invoke.py',
  '3.2': 'ch03_langchain_runtime/3_2_stream_and_batch.py',
  '3.3': 'ch03_langchain_runtime/3_3_astream_events.py',
  '3.4': 'ch03_langchain_runtime/3_4_structured_output.py',
  '4.1': 'ch04_semantic_search/4_1_embeddings.py',
  '4.2': 'ch04_semantic_search/4_2_document_index.py',
  '4.3': 'ch04_semantic_search/4_3_semantic_search.py',
  '4.4': 'ch04_semantic_search/4_4_keyword_vs_semantic.py',
  '5.1': 'ch05_rag_agent/5_1_define_tool.py',
  '5.2': 'ch05_rag_agent/5_2_search_tool.py',
  '5.3': 'ch05_rag_agent/5_3_rag_agent.py',
  '5.4': 'ch05_rag_agent/5_4_agent_events.py',
};

export default function LessonDetailPage() {
  const params = useParams();
  const lessonId = params.id as string;
  const [lesson, setLesson] = useState<Lesson | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [showCode, setShowCode] = useState(true);

  useEffect(() => {
    fetchLesson(lessonId)
      .then(setLesson)
      .catch((err: Error) => setError(err.message));
  }, [lessonId]);

  const handleGameComplete = async (
    exerciseId: string,
    score: number,
    isCorrect: boolean,
  ) => {
    await submitAttempt({
      student_id: DEMO_STUDENT_ID,
      lesson_id: lessonId,
      exercise_id: exerciseId,
      score,
      is_correct: isCorrect,
      time_spent_seconds: 120,
    });
  };

  if (error) {
    return <p className="text-red-600">{error}</p>;
  }

  if (!lesson) {
    return <p>加载课程...</p>;
  }

  const snippets = lesson.code_snippets ?? [];
  const isProviderLesson = lesson.id === 'lesson-llm-providers';
  const isEventsLesson = lesson.id === 'lesson-langchain-events';
  const isSemanticLesson = lesson.id === 'lesson-semantic-search';
  const isRagAgentLesson = lesson.id === 'lesson-rag-agent';
  const isRagConceptLesson = lesson.id === 'lesson-intro-rag';
  const isCodeOnlyLesson =
    isProviderLesson || isEventsLesson || isSemanticLesson || isRagAgentLesson;

  const lessonCrossLink =
    isRagConceptLesson ? (
      <div className="mb-6 rounded-xl border-l-4 border-green-500 bg-green-50 p-4 text-sm text-gray-700">
        <p className="font-semibold text-green-800">推荐路径 · 先概念，后机制</p>
        <p className="mt-1">
          本课聚焦 RAG「开卷考试」流程。想搞懂检索怎么算相似度？学完可继续{' '}
          <Link href="/lessons/lesson-semantic-search" className="font-medium text-kid-blue hover:underline">
            第六课 · 语义搜索
          </Link>
          ；或按课程列表中的「编程进阶路径」先学 L4–L6 再回本课。
        </p>
      </div>
    ) : isSemanticLesson ? (
      <div className="mb-6 rounded-xl border-l-4 border-teal-600 bg-teal-50 p-4 text-sm text-gray-700">
        <p className="font-semibold text-teal-800">与第三课共用检索引擎</p>
        <p className="mt-1">
          本课与{' '}
          <Link href="/lessons/lesson-intro-rag" className="font-medium text-kid-purple hover:underline">
            第三课 · RAG 概念
          </Link>{' '}
          使用同一知识库。若还没体验「检索 + 生成」完整流程，可先回第三课。
        </p>
      </div>
    ) : null;

  return (
    <div>
      <Link href="/lessons" className="mb-4 inline-block text-kid-purple hover:underline">
        ← 返回课程列表
      </Link>
      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
        <div>
          <h1 className="mb-2 text-3xl font-bold">{lesson.title}</h1>
          <p className="text-gray-600">{lesson.summary}</p>
        </div>
        {snippets.length > 0 && (
          <button
            type="button"
            onClick={() => setShowCode((v) => !v)}
            className="rounded-xl border-2 border-slate-700 bg-slate-900 px-4 py-2 text-sm font-bold text-white"
          >
            {showCode ? '隐藏编程参考 💻' : '显示编程参考 💻'}
          </button>
        )}
      </div>

      {lessonCrossLink}

      {showCode && snippets.length > 0 && (
        <div className="mb-8">
          <CodeReferenceList snippets={snippets} />
        </div>
      )}

      <div className="space-y-8">
        {lesson.exercises.map((exercise) => (
          <section key={exercise.id}>
            <h2 className="mb-4 text-xl font-bold">{exercise.title}</h2>
            <p className="mb-4 text-gray-600">{exercise.description}</p>

            {showCode && exercise.code_snippet_ids && exercise.code_snippet_ids.length > 0 && (
              <div className="mb-6">
                <CodeReferenceList
                  snippets={snippets}
                  filterIds={exercise.code_snippet_ids}
                />
              </div>
            )}

            {isCodeOnlyLesson && exercise.code_snippet_ids?.[0] && (
              <div className="mb-4 rounded-xl bg-blue-50 p-4 text-sm text-gray-700">
                <p className="mb-2 font-medium">
                  在终端运行配套代码（需配置 OPENAI_API_KEY）：
                </p>
                <code className="block rounded bg-white p-2 text-xs">
                  cd course_code && python{' '}
                  {SNIPPET_RUN_PATH[exercise.code_snippet_ids[0]] ??
                    `ch03_langchain_runtime/${exercise.code_snippet_ids[0]}.py`}
                </code>
                <p className="mt-2 text-xs text-gray-500">
                  官方指南：
                  <a
                    href="https://docs.langchain.com/oss/python/learn"
                    className="ml-1 text-kid-blue hover:underline"
                    target="_blank"
                    rel="noopener noreferrer"
                  >
                    LangChain Python Learn ↗
                  </a>
                </p>
              </div>
            )}

            {exercise.id === 'ex-semantic-search-lab' && (
              <SemanticSearchLab
                lessonId={lessonId}
                exerciseId={exercise.id}
                defaultQuery="怎么让AI回答更有创意？"
              />
            )}

            {exercise.id === 'ex-events-lab' && (
              <EventsLab
                lessonId={lessonId}
                exerciseId={exercise.id}
                defaultQuestion="langchain是什么?"
              />
            )}

            {exercise.id === 'ex-naming-master' && (
              <NamingMasterLab
                lessonId={lessonId}
                exerciseId={exercise.id}
                defaults={{ country: '中国', boy: '狗蛋', girl: '翠花' }}
              />
            )}

            {exercise.id === 'ex-rag-playground' && (
              <RagPlayground
                lessonId={lessonId}
                exerciseId={exercise.id}
                sampleQuestions={[
                  '什么是大语言模型？',
                  'RAG是什么意思？',
                  'LangChain链有哪些步骤？',
                ]}
              />
            )}

            {exercise.id === 'ex-rag-agent-lab' && (
              <RagAgentLab lessonId={lessonId} exerciseId={exercise.id} />
            )}

            {exercise.game_type === 'prompt_detective' && (
              <PromptDetectiveGame
                rounds={[
                  {
                    prompt_a: '写点东西',
                    prompt_b: '请用三个词描述太阳，像描述一个温暖的朋友',
                    correct: 'b',
                    explanation: '清楚的提示词有具体要求和例子！',
                  },
                  {
                    prompt_a: '告诉我关于狗的一切',
                    prompt_b: '请用一句话介绍金毛犬为什么适合当朋友',
                    correct: 'b',
                    explanation: '具体的问题更容易得到有用的回答！',
                  },
                ]}
                onComplete={(score) =>
                  void handleGameComplete(exercise.id, score, score >= 50)
                }
              />
            )}

            {exercise.game_type === 'retriever_treasure_hunt' && (
              <RetrieverTreasureHunt
                rounds={[
                  {
                    question: '什么是RAG？',
                    chunks: [
                      'RAG是检索增强生成，先找资料再回答。',
                      '今天天气很好，适合出去玩耍。',
                      '苹果是一种水果，富含维生素。',
                    ],
                    correct_index: 0,
                  },
                  {
                    question: '提示词有什么用？',
                    chunks: [
                      '足球是一项受欢迎的运动。',
                      '提示词是给AI的指令，越清楚越好。',
                      '月亮在晚上发光。',
                    ],
                    correct_index: 1,
                  },
                ]}
                onComplete={(score) =>
                  void handleGameComplete(exercise.id, score, score >= 50)
                }
              />
            )}

            {exercise.game_type === 'output_parser_fixit' && (
              <ParserFixItGame
                lessonId={lessonId}
                exerciseId={exercise.id}
                rounds={[
                  {
                    rawOutput:
                      '有个小朋友叫小明, 他有个朋友叫小红, 还有个朋友叫小华',
                    title: '叙述型乱输出',
                    problem:
                      'AI 没有返回逗号列表，而是把名字写进完整句子里。如果直接 split(",")，会得到整句片段而不是人名。',
                    hint: 'Parser 会识别为「叙述型」，用正则 叫(名字) 逐个提取。',
                    expectedNames: ['小明', '小红', '小华'],
                  },
                  {
                    rawOutput:
                      '名字：星星，月亮，太阳，云朵，彩虹，星星，月亮，太阳，云朵，彩虹',
                    title: '带标签 + 重复项',
                    problem:
                      '输出带有「名字：」前缀、中文逗号，且每个名字重复了两遍。 naive 分割会得到 10 项而非 5 个唯一名字。',
                    hint: 'Parser 会先清理前缀和标点，再 split，最后 dedupe 去重。',
                    expectedNames: ['星星', '月亮', '太阳', '云朵', '彩虹'],
                  },
                ]}
              />
            )}
          </section>
        ))}
      </div>
    </div>
  );
}
