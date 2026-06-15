'use client';

import { useState } from 'react';

interface Round {
  question: string;
  chunks: string[];
  correct_index: number;
}

interface RetrieverTreasureHuntProps {
  rounds: Round[];
  onComplete: (score: number) => void;
}

export function RetrieverTreasureHunt({ rounds, onComplete }: RetrieverTreasureHuntProps) {
  const [current, setCurrent] = useState(0);
  const [score, setScore] = useState(0);
  const [feedback, setFeedback] = useState<string | null>(null);
  const [finished, setFinished] = useState(false);

  const round = rounds[current];

  const handlePick = (index: number) => {
    const correct = index === round.correct_index;
    const newScore = score + (correct ? 50 : 0);
    setScore(newScore);
    setFeedback(
      correct
        ? '✅ 找到了！这就是最相关的资料片段！'
        : '❌ 这个片段和问题关系不大，再试试！',
    );

    setTimeout(() => {
      if (current + 1 >= rounds.length) {
        setFinished(true);
        onComplete(newScore);
      } else {
        setCurrent((c) => c + 1);
        setFeedback(null);
      }
    }, 1500);
  };

  if (finished) {
    return (
      <div className="rounded-2xl bg-kid-green/20 p-6 text-center">
        <div className="mb-2 text-4xl">🏴‍☠️</div>
        <p className="font-bold">寻宝完成！得分：{score}</p>
      </div>
    );
  }

  return (
    <div className="rounded-2xl border-2 border-kid-green bg-green-50 p-6">
      <h3 className="mb-2 text-lg font-bold">🏴‍☠️ 检索寻宝 — 第 {current + 1} 关</h3>
      <p className="mb-4 font-medium text-gray-700">问题：{round.question}</p>
      <p className="mb-3 text-sm text-gray-600">点击最相关的资料片段：</p>
      <div className="space-y-2">
        {round.chunks.map((chunk, index) => (
          <button
            key={index}
            type="button"
            onClick={() => handlePick(index)}
            className="block w-full rounded-xl border-2 border-gray-200 bg-white p-3 text-left hover:border-kid-green"
          >
            📄 {chunk}
          </button>
        ))}
      </div>
      {feedback && <p className="mt-4 font-medium">{feedback}</p>}
    </div>
  );
}
