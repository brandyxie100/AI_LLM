'use client';

import { useState } from 'react';

import { ChainVisualizer } from '@/components/ChainVisualizer';
import { useRagAgent } from '@/hooks/useRagAgent';
import { submitAttempt } from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

interface RagAgentLabProps {
  lessonId: string;
  exerciseId: string;
}

const SAMPLE_MESSAGES = [
  '你好呀！我是小明。',
  '什么是 RAG？用小学生能懂的话解释。',
  '怎么让 AI 回答更有创意？',
];

export function RagAgentLab({ lessonId, exerciseId }: RagAgentLabProps) {
  const { result, loading, error, chat } = useRagAgent();
  const [message, setMessage] = useState(SAMPLE_MESSAGES[0] ?? '');

  const handleChat = async () => {
    const data = await chat(message);
    if (!data) {
      return;
    }
    const usedTool = data.tool_calls.length > 0;
    await submitAttempt({
      student_id: DEMO_STUDENT_ID,
      lesson_id: lessonId,
      exercise_id: exerciseId,
      score: usedTool ? 100 : 70,
      is_correct: true,
      response_payload: {
        message,
        tool_calls: data.tool_calls.map((t) => t.name),
        used_tool: usedTool,
      },
      time_spent_seconds: 90,
    });
  };

  return (
    <div className="space-y-6 rounded-2xl border-2 border-indigo-500 bg-indigo-50 p-6">
      <h3 className="text-lg font-bold">🤖 RAG Agent 实验室</h3>
      <div className="rounded-xl border-l-4 border-indigo-600 bg-white p-4 text-sm text-gray-700">
        <p className="font-semibold text-indigo-800">本课重点：Agent 决策（要不要查资料）</p>
        <p className="mt-2">
          你可以输入一句话，看 Agent 是直接回答，还是先调用工具{' '}
          <span className="font-mono">search_knowledge_base</span> 去查资料再回答。
        </p>
      </div>

      <div className="flex flex-wrap gap-2">
        {SAMPLE_MESSAGES.map((m) => (
          <button
            key={m}
            type="button"
            onClick={() => setMessage(m)}
            className="rounded-full bg-white px-3 py-1 text-sm hover:bg-indigo-100"
          >
            {m}
          </button>
        ))}
      </div>

      <input
        value={message}
        onChange={(e) => setMessage(e.target.value)}
        className="w-full rounded-xl border-2 border-gray-200 p-3"
        placeholder="输入一句话和 Agent 聊天..."
      />

      <button
        type="button"
        onClick={handleChat}
        disabled={loading || !message.trim()}
        className="rounded-xl bg-indigo-600 px-6 py-3 font-bold text-white disabled:opacity-50"
      >
        {loading ? '思考中...' : '▶ 发送给 Agent'}
      </button>

      {error && <p className="text-red-600">{error}</p>}

      {result && (
        <>
          <div className="rounded-xl bg-white p-4">
            <p className="mb-2 font-bold">Agent 回答：</p>
            <p>{result.answer}</p>
            {result.used_mock ? (
              <p className="mt-2 text-xs text-gray-500">
                演示模式（未配置 LLM API Key）：用规则模拟“是否调用工具”
              </p>
            ) : (
              result.llm_provider && (
                <p className="mt-2 text-xs text-green-700">
                  已连接 {result.llm_provider} 模型（可真实 tool calling）
                </p>
              )
            )}
          </div>

          <div className="rounded-xl bg-white p-4">
            <p className="mb-2 font-bold">🧰 工具调用记录：</p>
            {result.tool_calls.length === 0 ? (
              <p className="text-sm text-gray-500">本次没有调用工具（直接回答）。</p>
            ) : (
              <div className="space-y-3">
                {result.tool_calls.map((tc, idx) => (
                  <div key={`${tc.name}-${idx}`} className="rounded-lg bg-gray-50 p-3 text-sm">
                    <div className="mb-1 text-xs text-gray-500">Tool: {tc.name}</div>
                    <div className="mb-1">
                      <span className="text-xs font-semibold text-gray-700">输入：</span>{' '}
                      <span>{tc.input}</span>
                    </div>
                    <div>
                      <span className="text-xs font-semibold text-gray-700">输出：</span>
                      <pre className="mt-1 whitespace-pre-wrap rounded bg-white p-2 text-xs">
                        {tc.output}
                      </pre>
                    </div>
                  </div>
                ))}
              </div>
            )}
          </div>

          {result.trace.length > 0 && <ChainVisualizer trace={result.trace} />}
        </>
      )}
    </div>
  );
}

