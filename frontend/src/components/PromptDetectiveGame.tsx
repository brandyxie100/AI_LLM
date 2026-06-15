'use client';

import { useState } from 'react';

interface Round {
  prompt_a: string;
  prompt_b: string;
  correct: string;
  explanation: string;
}

interface PromptDetectiveGameProps {
  rounds: Round[];
  onComplete: (score: number) => void;
}

export function PromptDetectiveGame({ rounds, onComplete }: PromptDetectiveGameProps) {
  const [current, setCurrent] = useState(0);
  const [score, setScore] = useState(0);
  const [feedback, setFeedback] = useState<string | null>(null);
  const [finished, setFinished] = useState(false);

  const round = rounds[current];

  const handleChoice = (choice: 'a' | 'b') => {
    const correct = round.correct === choice;
    const newScore = score + (correct ? 50 : 0);
    setScore(newScore);
    setFeedback(correct ? `✅ 太棒了！${round.explanation}` : `❌ ${round.explanation}`);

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
        <div className="text-4xl mb-2">🕵️</div>
        <p className="font-bold">游戏完成！得分：{score}</p>
      </div>
    );
  }

  return (
    <div className="rounded-2xl border-2 border-kid-yellow bg-yellow-50 p-6">
      <h3 className="mb-4 text-lg font-bold">🕵️ 提示词侦探 — 第 {current + 1} 关</h3>
      <p className="mb-4 text-gray-600">哪个提示词会让 AI 给出更好的回答？</p>
      <div className="grid gap-3 md:grid-cols-2">
        <button
          type="button"
          onClick={() => handleChoice('a')}
          className="rounded-xl border-2 border-gray-200 bg-white p-4 text-left hover:border-kid-blue"
        >
          <span className="font-bold text-kid-blue">A:</span> {round.prompt_a}
        </button>
        <button
          type="button"
          onClick={() => handleChoice('b')}
          className="rounded-xl border-2 border-gray-200 bg-white p-4 text-left hover:border-kid-purple"
        >
          <span className="font-bold text-kid-purple">B:</span> {round.prompt_b}
        </button>
      </div>
      {feedback && <p className="mt-4 font-medium">{feedback}</p>}
    </div>
  );
}
