'use client';

import Link from 'next/link';
import { useState } from 'react';

import { ChainVisualizer } from '@/components/ChainVisualizer';
import { useRag } from '@/hooks/useRag';
import { submitAttempt } from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

interface RagPlaygroundProps {
  lessonId: string;
  exerciseId: string;
  sampleQuestions: string[];
}

export function RagPlayground({
  lessonId,
  exerciseId,
  sampleQuestions,
}: RagPlaygroundProps) {
  const { result, loading, error, query } = useRag();
  const [question, setQuestion] = useState(sampleQuestions[0] ?? '');

  const handleQuery = async () => {
    const data = await query(question);
    if (data) {
      await submitAttempt({
        student_id: DEMO_STUDENT_ID,
        lesson_id: lessonId,
        exercise_id: exerciseId,
        score: data.evidence.length > 0 ? 90 : 50,
        is_correct: data.evidence.length > 0,
        response_payload: { question, answer: data.answer },
        time_spent_seconds: 90,
      });
    }
  };

  return (
    <div className="space-y-6 rounded-2xl border-2 border-kid-green bg-green-50 p-6">
      <h3 className="text-lg font-bold">🔍 RAG 问答实验室</h3>

      <div className="rounded-xl border-l-4 border-green-500 bg-white p-4 text-sm text-gray-700">
        <p className="font-semibold text-green-800">本课重点：RAG 概念（先检索，再生成）</p>
        <p className="mt-2">
          检索步骤与{' '}
          <Link href="/lessons/lesson-semantic-search" className="font-medium text-kid-blue hover:underline">
            第六课 · 语义搜索
          </Link>{' '}
          共用同一引擎。未配置 API Key 时使用<strong>演示向量</strong>；配置后自动升级为
          OpenAI Embeddings。
        </p>
        <p className="mt-2 text-xs text-gray-500">
          想理解「相似度怎么算、关键词 vs 语义有何不同」？学完本课概念后，推荐继续第六课。
        </p>
      </div>

      <div className="flex flex-wrap gap-2">
        {sampleQuestions.map((q) => (
          <button
            key={q}
            type="button"
            onClick={() => setQuestion(q)}
            className="rounded-full bg-white px-3 py-1 text-sm hover:bg-kid-green/20"
          >
            {q}
          </button>
        ))}
      </div>
      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        className="w-full rounded-xl border-2 p-3"
        placeholder="输入你的问题..."
      />
      <button
        type="button"
        onClick={handleQuery}
        disabled={loading || !question.trim()}
        className="rounded-xl bg-kid-green px-6 py-3 font-bold text-white disabled:opacity-50"
      >
        {loading ? '检索中...' : '🔎 开始 RAG 检索'}
      </button>
      {error && <p className="text-red-600">{error}</p>}
      {result && (
        <>
          <div className="rounded-xl bg-white p-4">
            <p className="mb-2 font-bold">AI 回答：</p>
            <p>{result.answer}</p>
            {result.used_mock ? (
              <p className="mt-2 text-xs text-gray-500">生成步骤：演示模式（未配置 LLM API Key）</p>
            ) : (
              result.llm_provider && (
                <p className="mt-2 text-xs text-green-700">
                  生成步骤：已连接 {result.llm_provider} 模型
                </p>
              )
            )}
          </div>
          <div>
            <p className="mb-2 font-bold">📚 检索到的资料证据：</p>
            {result.used_mock_embeddings ? (
              <p className="mb-2 text-xs text-gray-500">检索：演示向量（与第六课相同引擎）</p>
            ) : (
              <p className="mb-2 text-xs text-green-700">检索：OpenAI Embeddings 语义搜索</p>
            )}
            <div className="space-y-2">
              {result.evidence.map((ev) => (
                <div
                  key={ev.chunk_id}
                  className="rounded-xl border-l-4 border-kid-yellow bg-white p-3"
                >
                  <div className="text-xs text-gray-500">
                    {ev.document_title} · 相似度 {ev.score}
                  </div>
                  <p className="text-sm">{ev.content}</p>
                </div>
              ))}
            </div>
          </div>
          <ChainVisualizer trace={result.trace} />
        </>
      )}
    </div>
  );
}
