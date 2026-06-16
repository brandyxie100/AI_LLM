'use client';

import { useState } from 'react';

import { ChainVisualizer } from '@/components/ChainVisualizer';
import { useNamingMaster } from '@/hooks/useNamingMaster';
import { submitAttempt } from '@/lib/api';
import { DEMO_STUDENT_ID } from '@/lib/constants';

interface NamingMasterLabProps {
  lessonId: string;
  exerciseId: string;
  defaults: { country: string; boy: string; girl: string };
}

export function NamingMasterLab({ lessonId, exerciseId, defaults }: NamingMasterLabProps) {
  const { result, loading, error, run } = useNamingMaster();
  const [country, setCountry] = useState(defaults.country);
  const [boy, setBoy] = useState(defaults.boy);
  const [girl, setGirl] = useState(defaults.girl);

  const handleRun = async () => {
    const data = await run(country, boy, girl);
    if (data) {
      await submitAttempt({
        student_id: DEMO_STUDENT_ID,
        lesson_id: lessonId,
        exercise_id: exerciseId,
        score: 100,
        is_correct: true,
        response_payload: { names: data.names },
        time_spent_seconds: 60,
      });
    }
  };

  return (
    <div className="space-y-6 rounded-2xl border-2 border-kid-purple bg-purple-50 p-6">
      <h3 className="text-lg font-bold">✨ 起名大师 2.0 实验室</h3>
      <div className="grid gap-3 md:grid-cols-3">
        <label className="block">
          <span className="text-sm font-medium">国家/风格</span>
          <input
            value={country}
            onChange={(e) => setCountry(e.target.value)}
            className="mt-1 w-full rounded-xl border p-2"
          />
        </label>
        <label className="block">
          <span className="text-sm font-medium">男孩示例名</span>
          <input
            value={boy}
            onChange={(e) => setBoy(e.target.value)}
            className="mt-1 w-full rounded-xl border p-2"
          />
        </label>
        <label className="block">
          <span className="text-sm font-medium">女孩示例名</span>
          <input
            value={girl}
            onChange={(e) => setGirl(e.target.value)}
            className="mt-1 w-full rounded-xl border p-2"
          />
        </label>
      </div>
      <button
        type="button"
        onClick={handleRun}
        disabled={loading}
        className="rounded-xl bg-kid-purple px-6 py-3 font-bold text-white disabled:opacity-50"
      >
        {loading ? '运行中...' : '▶ 运行 LangChain 链'}
      </button>
      {error && <p className="text-red-600">{error}</p>}
      {result && (
        <>
          <div className="rounded-xl bg-white p-4">
            <p className="mb-2 font-bold">生成的名字：</p>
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
            {result.used_mock ? (
              <p className="mt-2 text-xs text-gray-500">演示模式（未配置 API Key）</p>
            ) : (
              result.llm_provider && (
                <p className="mt-2 text-xs text-green-700">
                  已连接 {result.llm_provider} 模型，以上为真实生成结果
                </p>
              )
            )}
          </div>
          <ChainVisualizer trace={result.trace} />
        </>
      )}
    </div>
  );
}
