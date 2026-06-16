'use client';

import Link from 'next/link';
import { useState } from 'react';

import { ChainVisualizer } from '@/components/ChainVisualizer';
import {
  runSemanticSearch,
  submitAttempt,
  type RetrievalEvidence,
  type SemanticSearchResult,
} from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

interface SemanticSearchLabProps {
  lessonId: string;
  exerciseId: string;
  defaultQuery?: string;
}

const SAMPLE_QUERIES = [
  '怎么让AI回答更有创意？',
  '什么是RAG？',
  'Embedding有什么用？',
];

function ResultList({
  title,
  results,
  emptyHint,
  accent,
}: {
  title: string;
  results: RetrievalEvidence[];
  emptyHint: string;
  accent: string;
}) {
  return (
    <div className={`rounded-xl border-2 ${accent} bg-white p-4`}>
      <p className="mb-3 font-bold">{title}</p>
      {results.length === 0 ? (
        <p className="text-sm text-gray-500">{emptyHint}</p>
      ) : (
        <div className="space-y-2">
          {results.map((item) => (
            <div key={item.chunk_id} className="rounded-lg bg-gray-50 p-3 text-sm">
              <div className="mb-1 text-xs text-gray-500">
                {item.document_title} · 相似度 {item.score}
              </div>
              <p>{item.content}</p>
            </div>
          ))}
        </div>
      )}
    </div>
  );
}

export function SemanticSearchLab({
  lessonId,
  exerciseId,
  defaultQuery = '怎么让AI回答更有创意？',
}: SemanticSearchLabProps) {
  const [query, setQuery] = useState(defaultQuery);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<SemanticSearchResult | null>(null);

  const handleSearch = async () => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await runSemanticSearch({ query, mode: 'both' });
      setResult(data);
      const semanticWin =
        data.semantic_results.length > 0 && data.keyword_results.length === 0;
      await submitAttempt({
        student_id: DEMO_STUDENT_ID,
        lesson_id: lessonId,
        exercise_id: exerciseId,
        score: semanticWin ? 100 : 70,
        is_correct: data.semantic_results.length > 0,
        response_payload: { query, semantic_count: data.semantic_results.length },
        time_spent_seconds: 90,
      });
    } catch (err) {
      setError(err instanceof Error ? err.message : '搜索失败');
    } finally {
      setLoading(false);
    }
  };

  const semanticWins =
    result &&
    result.semantic_results.length > 0 &&
    result.keyword_results.length === 0;

  return (
    <div className="space-y-6 rounded-2xl border-2 border-teal-500 bg-teal-50 p-6">
      <h3 className="text-lg font-bold">🔎 语义搜索实验室</h3>
      <div className="rounded-xl border-l-4 border-teal-600 bg-white p-4 text-sm text-gray-700">
        <p className="font-semibold text-teal-800">本课重点：检索机制（向量与相似度）</p>
        <p className="mt-2">
          与{' '}
          <Link href="/lessons/lesson-intro-rag" className="font-medium text-kid-purple hover:underline">
            第三课 · RAG 概念
          </Link>{' '}
          共用同一知识库与检索引擎。第三课体验「先检索再生成」；本课深入理解关键词 vs 语义搜索的差异。
        </p>
      </div>
      <p className="text-sm text-gray-600">
        并排对比两种搜索：关键词要求字面匹配；语义搜索理解「意思」，即使用词不同也能找到相关资料。
      </p>

      <div className="flex flex-wrap gap-2">
        {SAMPLE_QUERIES.map((q) => (
          <button
            key={q}
            type="button"
            onClick={() => setQuery(q)}
            className="rounded-full bg-white px-3 py-1 text-sm hover:bg-teal-100"
          >
            {q}
          </button>
        ))}
      </div>

      <input
        value={query}
        onChange={(e) => setQuery(e.target.value)}
        className="w-full rounded-xl border-2 border-gray-200 p-3"
        placeholder="输入搜索问题..."
      />

      <button
        type="button"
        onClick={handleSearch}
        disabled={loading || !query.trim()}
        className="rounded-xl bg-teal-600 px-6 py-3 font-bold text-white disabled:opacity-50"
      >
        {loading ? '检索中...' : '▶ 对比两种搜索'}
      </button>

      {error && <p className="text-red-600">{error}</p>}

      {result && (
        <>
          {result.used_mock_embeddings ? (
            <p className="text-xs text-gray-500">
              演示模式（本地向量）；配置 OPENAI_API_KEY 可使用真实 Embeddings API
            </p>
          ) : (
            <p className="text-xs text-green-700">已连接 OpenAI Embeddings</p>
          )}

          {semanticWins && (
            <p className="rounded-xl bg-green-100 p-3 text-sm font-medium text-green-800">
              关键词搜索没找到，但语义搜索成功了！这就是「按意思找资料」的力量。
            </p>
          )}

          <div className="grid gap-4 md:grid-cols-2">
            <ResultList
              title="关键词搜索 Keyword"
              results={result.keyword_results}
              emptyHint="未找到包含相同字词的文档（字面匹配失败）"
              accent="border-orange-300"
            />
            <ResultList
              title="语义搜索 Semantic"
              results={result.semantic_results}
              emptyHint="未找到语义相近的文档"
              accent="border-teal-400"
            />
          </div>

          {result.trace.length > 0 && <ChainVisualizer trace={result.trace} />}
        </>
      )}
    </div>
  );
}
