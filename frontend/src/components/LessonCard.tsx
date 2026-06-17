import Link from 'next/link';

import type { Lesson } from '@/lib/api';

interface LessonCardProps {
  lesson: Lesson;
}

const MODULE_EMOJI: Record<string, string> = {
  llm_basics: '🤖',
  langchain_core: '🔗',
  intro_rag: '🔍',
  llm_providers: '🔌',
  langchain_runtime: '⚡',
  semantic_search: '🔎',
};

export function LessonCard({ lesson }: LessonCardProps) {
  return (
    <Link
      href={`/lessons/${lesson.id}`}
      className="block rounded-3xl border-2 border-kid-blue/30 bg-white p-6 shadow-md transition hover:-translate-y-1 hover:shadow-xl"
    >
      <div className="mb-2 text-4xl">{MODULE_EMOJI[lesson.module] ?? '📚'}</div>
      <h2 className="mb-2 text-xl font-bold text-gray-800">{lesson.title}</h2>
      <p className="text-sm text-gray-600">{lesson.summary}</p>
      <div className="mt-4 text-sm font-semibold text-kid-purple">
        {lesson.exercises.length} 个互动练习 →
      </div>
    </Link>
  );
}
