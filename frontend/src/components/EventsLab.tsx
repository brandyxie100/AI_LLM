'use client';

import { useState } from 'react';

import { ChainVisualizer } from '@/components/ChainVisualizer';
import {
  runLlmEvents,
  submitAttempt,
  type LlmEventMode,
  type LlmEventsRunResult,
} from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

interface EventsLabProps {
  lessonId: string;
  exerciseId: string;
  defaultQuestion?: string;
}

const MODES: Array<{ mode: LlmEventMode; label: string; hint: string }> = [
  { mode: 'invoke', label: 'invoke', hint: '同步一次性返回完整回答' },
  { mode: 'stream', label: 'stream', hint: '逐块流式输出（打字机效果）' },
  { mode: 'batch', label: 'batch', hint: '一次提交多个问题' },
  {
    mode: 'astream_events',
    label: 'astream_events',
    hint: '标准化事件标签 v2（on_chat_model_*）',
  },
  {
    mode: 'structured',
    label: 'structured',
    hint: 'with_structured_output 返回 Pydantic 对象',
  },
];

export function EventsLab({
  lessonId,
  exerciseId,
  defaultQuestion = 'langchain是什么?',
}: EventsLabProps) {
  const [mode, setMode] = useState<LlmEventMode>('invoke');
  const [question, setQuestion] = useState(defaultQuestion);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);
  const [result, setResult] = useState<LlmEventsRunResult | null>(null);

  const handleRun = async () => {
    setLoading(true);
    setError(null);
    setResult(null);
    try {
      const data = await runLlmEvents({
        mode,
        question,
        questions:
          mode === 'batch'
            ? ['langchain作者是谁？', 'Langchain的竞品有哪些？']
            : undefined,
      });
      setResult(data);
      await submitAttempt({
        student_id: DEMO_STUDENT_ID,
        lesson_id: lessonId,
        exercise_id: exerciseId,
        score: 100,
        is_correct: true,
        response_payload: { mode, question },
        time_spent_seconds: 90,
      });
    } catch (err) {
      setError(err instanceof Error ? err.message : '运行失败');
    } finally {
      setLoading(false);
    }
  };

  const selectedMode = MODES.find((item) => item.mode === mode);

  return (
    <div className="space-y-6 rounded-2xl border-2 border-kid-blue bg-blue-50 p-6">
      <h3 className="text-lg font-bold">⚡ LangChain 运行时实验室</h3>
      <p className="text-sm text-gray-600">
        选择一种调用方式，观察 invoke / stream / batch / astream_events / structured output 的差异。
      </p>

      <div className="flex flex-wrap gap-2">
        {MODES.map((item) => (
          <button
            key={item.mode}
            type="button"
            onClick={() => setMode(item.mode)}
            className={`rounded-full px-4 py-2 text-sm font-medium ${
              mode === item.mode
                ? 'bg-kid-blue text-white'
                : 'bg-white text-gray-700 hover:bg-kid-blue/10'
            }`}
          >
            {item.label}
          </button>
        ))}
      </div>

      {selectedMode && (
        <p className="text-sm text-gray-700">
          <span className="font-semibold">{selectedMode.label}：</span>
          {selectedMode.hint}
        </p>
      )}

      <input
        value={question}
        onChange={(e) => setQuestion(e.target.value)}
        className="w-full rounded-xl border-2 border-gray-200 p-3"
        placeholder="输入问题..."
      />

      <button
        type="button"
        onClick={handleRun}
        disabled={loading || !question.trim()}
        className="rounded-xl bg-kid-blue px-6 py-3 font-bold text-white disabled:opacity-50"
      >
        {loading ? '运行中...' : `▶ 运行 ${mode}`}
      </button>

      {error && <p className="text-red-600">{error}</p>}

      {result && (
        <>
          {result.used_mock ? (
            <p className="text-xs text-gray-500">演示模式（未配置 API Key）</p>
          ) : (
            result.llm_provider && (
              <p className="text-xs text-green-700">已连接 {result.llm_provider} 模型</p>
            )
          )}

          {result.answer && mode !== 'batch' && (
            <div className="rounded-xl bg-white p-4">
              <p className="mb-2 font-bold">回答：</p>
              <p>{result.answer}</p>
            </div>
          )}

          {result.chunks && mode === 'stream' && (
            <div className="rounded-xl bg-white p-4">
              <p className="mb-2 font-bold">stream 块（{result.chunks.length} 块）：</p>
              <p className="font-mono text-sm">
                {result.chunks.map((chunk) => `${chunk}|`).join('')}
              </p>
            </div>
          )}

          {result.answers && mode === 'batch' && (
            <div className="space-y-2 rounded-xl bg-white p-4">
              <p className="font-bold">batch 结果：</p>
              {result.answers.map((answer, idx) => (
                <div key={answer} className="rounded-lg bg-blue-50 p-3 text-sm">
                  <span className="font-medium">[{idx + 1}] </span>
                  {answer}
                </div>
              ))}
            </div>
          )}

          {result.events && mode === 'astream_events' && (
            <div className="rounded-xl bg-white p-4">
              <p className="mb-2 font-bold">标准化事件流（{result.events.length} 条）：</p>
              <div className="max-h-64 space-y-2 overflow-y-auto font-mono text-xs">
                {result.events.map((event, idx) => (
                  <div key={`${event.event}-${idx}`} className="rounded bg-slate-50 p-2">
                    event={event.event} | name={event.name}
                  </div>
                ))}
              </div>
            </div>
          )}

          {result.structured_output && mode === 'structured' && (
            <div className="rounded-xl bg-white p-4">
              <p className="mb-2 font-bold">structured output：</p>
              <pre className="overflow-x-auto rounded bg-slate-900 p-3 text-xs text-green-300">
                {JSON.stringify(result.structured_output, null, 2)}
              </pre>
            </div>
          )}

          {result.trace.length > 0 && <ChainVisualizer trace={result.trace} />}
        </>
      )}
    </div>
  );
}
