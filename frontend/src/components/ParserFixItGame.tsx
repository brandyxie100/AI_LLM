'use client';

import { useState } from 'react';

interface ParserFixItGameProps {
  brokenOutputs: string[];
  expectedCount: number;
  onComplete: (score: number) => void;
}

export function ParserFixItGame({
  brokenOutputs,
  expectedCount,
  onComplete,
}: ParserFixItGameProps) {
  const [index, setIndex] = useState(0);
  const [input, setInput] = useState('');
  const [score, setScore] = useState(0);
  const [message, setMessage] = useState<string | null>(null);
  const [finished, setFinished] = useState(false);

  const broken = brokenOutputs[index];

  const handleSubmit = () => {
    const parts = input
      .split(',')
      .map((p) => p.trim())
      .filter(Boolean);
    const correct = parts.length === expectedCount;
    const newScore = score + (correct ? 50 : 0);
    setScore(newScore);
    setMessage(
      correct
        ? `✅ 解析成功！得到 ${parts.length} 个名字：${parts.join('、')}`
        : `❌ 应该有 ${expectedCount} 个名字，你得到了 ${parts.length} 个`,
    );

    setTimeout(() => {
      if (index + 1 >= brokenOutputs.length) {
        setFinished(true);
        onComplete(newScore);
      } else {
        setIndex((i) => i + 1);
        setInput('');
        setMessage(null);
      }
    }, 1500);
  };

  if (finished) {
    return (
      <div className="rounded-2xl bg-kid-pink/20 p-6 text-center">
        <div className="mb-2 text-4xl">🔧</div>
        <p className="font-bold">修修乐完成！得分：{score}</p>
      </div>
    );
  }

  return (
    <div className="rounded-2xl border-2 border-kid-pink bg-pink-50 p-6">
      <h3 className="mb-4 text-lg font-bold">🔧 解析器修修乐</h3>
      <p className="mb-2 text-sm text-gray-600">AI 输出了：</p>
      <pre className="mb-4 rounded bg-white p-3 text-sm">{broken}</pre>
      <p className="mb-2 text-sm">用逗号分隔，整理成 {expectedCount} 个名字：</p>
      <input
        type="text"
        value={input}
        onChange={(e) => setInput(e.target.value)}
        className="mb-3 w-full rounded-xl border-2 border-gray-200 p-3"
        placeholder="例如：小明, 小红, 小华"
      />
      <button
        type="button"
        onClick={handleSubmit}
        className="rounded-xl bg-kid-pink px-6 py-2 font-bold text-white"
      >
        解析！
      </button>
      {message && <p className="mt-3 font-medium">{message}</p>}
    </div>
  );
}
