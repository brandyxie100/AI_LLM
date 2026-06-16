'use client';

import { useEffect, useState } from 'react';
import Link from 'next/link';
import { useParams } from 'next/navigation';

import { CodeReferenceList } from '@/components/CodeReferencePanel';
import { NamingMasterLab } from '@/components/NamingMasterLab';
import { ParserFixItGame } from '@/components/ParserFixItGame';
import { PromptDetectiveGame } from '@/components/PromptDetectiveGame';
import { RagPlayground } from '@/components/RagPlayground';
import { RetrieverTreasureHunt } from '@/components/RetrieverTreasureHunt';
import { fetchLesson, submitAttempt, type Lesson } from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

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

            {isProviderLesson && (
              <div className="mb-4 rounded-xl bg-blue-50 p-4 text-sm text-gray-700">
                <p className="mb-2 font-medium">
                  在终端运行配套代码（需配置对应 API Key）：
                </p>
                <code className="block rounded bg-white p-2 text-xs">
                  cd course_code && python {exercise.code_snippet_ids?.[0] === '2.1'
                    ? 'ch02_providers/2_1_openai.py'
                    : exercise.code_snippet_ids?.[0] === '2.2'
                      ? 'ch02_providers/2_2_deepseek.py'
                      : 'ch02_providers/2_3_anthropic.py'}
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
                brokenOutputs={['小明, 小红, 小华', '名字: 星星, 月亮, 太阳']}
                expectedCount={3}
                onComplete={(score) =>
                  void handleGameComplete(exercise.id, score, score >= 50)
                }
              />
            )}
          </section>
        ))}
      </div>
    </div>
  );
}
