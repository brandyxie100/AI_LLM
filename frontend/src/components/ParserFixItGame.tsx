'use client';

import { useState } from 'react';

import { ChainVisualizer } from '@/components/ChainVisualizer';
import { runParserFixIt, submitAttempt, type ParserFixItResult } from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

export interface ParserRound {
  rawOutput: string;
  title: string;
  hint: string;
  problem: string;
  expectedNames: string[];
}

interface ParserFixItGameProps {
  lessonId: string;
  exerciseId: string;
  rounds: ParserRound[];
}

const STRATEGY_LABELS: Record<string, string> = {
  narrative: '叙述型 — 名字藏在句子里',
  labeled_list: '带标签列表 — 有「名字：」前缀',
  plain_list: '普通逗号列表',
};

export function ParserFixItGame({ lessonId, exerciseId, rounds }: ParserFixItGameProps) {
  const [index, setIndex] = useState(0);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<ParserFixItResult | null>(null);
  const [score, setScore] = useState(0);
  const [message, setMessage] = useState<string | null>(null);
  const [finished, setFinished] = useState(false);

  const round = rounds[index];

  const namesMatch = (parsed: string[], expected: string[]) =>
    parsed.length === expected.length && parsed.every((name, i) => name === expected[i]);

  const handleParse = async () => {
    setLoading(true);
    setError(null);
    setResult(null);
    setMessage(null);

    try {
      const data = await runParserFixIt(round.rawOutput);
      setResult(data);

      const correct = namesMatch(data.names, round.expectedNames);
      const roundScore = correct ? 50 : 0;
      const newScore = score + roundScore;
      setScore(newScore);
      setMessage(
        correct
          ? `✅ 解析成功！经过 ${data.trace.length} 步处理，得到正确的名字列表。`
          : `❌ 期望 ${round.expectedNames.join('、')}，实际得到 ${data.names.join('、') || '（空）'}`,
      );

      if (index + 1 >= rounds.length) {
        setFinished(true);
        await submitAttempt({
          student_id: DEMO_STUDENT_ID,
          lesson_id: lessonId,
          exercise_id: exerciseId,
          score: newScore,
          is_correct: newScore >= 50,
          response_payload: {
            parsed_names: data.names,
            raw_output: round.rawOutput,
            strategy: data.strategy,
          },
          time_spent_seconds: 120,
        });
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : '解析失败');
    } finally {
      setLoading(false);
    }
  };

  const handleNextRound = () => {
    setIndex((i) => i + 1);
    setResult(null);
    setMessage(null);
  };

  if (finished) {
    return (
      <div className="rounded-2xl bg-kid-pink/20 p-6 text-center">
        <div className="mb-2 text-4xl">🔧</div>
        <p className="font-bold">修修乐完成！得分：{score}</p>
        <p className="mt-2 text-sm text-gray-600">
          你学会了 OutputParser 的五步流程：识别 → 清理 → 提取 → 去重 → 验证
        </p>
      </div>
    );
  }

  return (
    <div className="space-y-5 rounded-2xl border-2 border-kid-pink bg-pink-50 p-6">
      <div>
        <h3 className="text-lg font-bold">🔧 解析器修修乐</h3>
        <p className="mt-1 text-sm text-gray-600">
          第 {index + 1} / {rounds.length} 关 · {round.title}
        </p>
      </div>

      <div className="rounded-xl border-l-4 border-amber-400 bg-amber-50 p-4 text-sm">
        <p className="font-semibold text-amber-900">🤔 这关的「乱法」</p>
        <p className="mt-1 text-amber-800">{round.problem}</p>
        <p className="mt-2 text-amber-700">{round.hint}</p>
      </div>

      <div>
        <p className="mb-2 text-sm font-medium text-gray-700">AI 原始输出（字符串）：</p>
        <pre className="rounded-xl border bg-white p-3 text-sm leading-relaxed">{round.rawOutput}</pre>
      </div>

      <div className="rounded-xl bg-white/70 p-3 text-xs text-gray-600">
        <p className="font-medium">OutputParser 会做什么？</p>
        <ol className="mt-2 list-inside list-decimal space-y-1">
          <li>识别输出类型（叙述 / 带标签 / 普通列表）</li>
          <li>清理文本（统一标点、去掉前缀）</li>
          <li>提取名字（正则「叫XXX」或逗号分割）</li>
          <li>去重（如有重复项）</li>
          <li>验证并返回 Python list</li>
        </ol>
      </div>

      <button
        type="button"
        onClick={handleParse}
        disabled={loading}
        className="rounded-xl bg-kid-pink px-6 py-2 font-bold text-white disabled:opacity-50"
      >
        {loading ? '逐步解析中...' : '▶ 运行 OutputParser'}
      </button>

      {error && <p className="text-red-600">{error}</p>}
      {message && <p className="font-medium">{message}</p>}

      {result && (
        <>
          <div className="rounded-xl bg-white p-4">
            <p className="mb-1 text-xs text-gray-500">
              识别策略：{STRATEGY_LABELS[result.strategy] ?? result.strategy}
            </p>
            <p className="mb-2 font-bold">最终解析结果（Python list）：</p>
            <div className="flex flex-wrap gap-2">
              {result.names.map((name) => (
                <span
                  key={name}
                  className="rounded-full bg-kid-yellow px-4 py-1 font-medium"
                >
                  {name}
                </span>
              ))}
            </div>
            <p className="mt-3 font-mono text-xs text-gray-600">
              {JSON.stringify(result.names)}
            </p>
          </div>

          <div className="space-y-3">
            <p className="font-bold text-gray-800">📋 逐步解析过程</p>
            {result.trace.map((step, stepIndex) => (
              <div
                key={`${step.step}-${stepIndex}`}
                className="rounded-xl border-2 border-pink-200 bg-white p-4"
              >
                <div className="mb-2 flex items-center gap-2">
                  <span className="rounded-full bg-kid-pink px-2 py-0.5 text-xs font-bold text-white">
                    {stepIndex + 1}
                  </span>
                  <span className="font-bold">{step.label}</span>
                </div>
                {step.explanation && (
                  <p className="mb-3 text-sm leading-relaxed text-gray-700">{step.explanation}</p>
                )}
                <div className="grid gap-2 md:grid-cols-2">
                  <div>
                    <p className="mb-1 text-xs font-medium text-gray-500">输入</p>
                    <pre className="max-h-24 overflow-auto rounded bg-gray-50 p-2 text-xs">
                      {step.input_data}
                    </pre>
                  </div>
                  <div>
                    <p className="mb-1 text-xs font-medium text-gray-500">输出</p>
                    <pre className="max-h-24 overflow-auto rounded bg-green-50 p-2 text-xs">
                      {step.output_data}
                    </pre>
                  </div>
                </div>
              </div>
            ))}
          </div>

          <ChainVisualizer trace={result.trace} />

          {index + 1 < rounds.length && (
            <button
              type="button"
              onClick={handleNextRound}
              className="rounded-xl border-2 border-kid-pink px-6 py-2 font-bold text-kid-pink"
            >
              下一关 →
            </button>
          )}
        </>
      )}
    </div>
  );
}
