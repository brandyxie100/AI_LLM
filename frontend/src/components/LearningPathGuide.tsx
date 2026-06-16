import Link from 'next/link';

import { LEARNING_PATHS, LESSON_SHORT_LABELS } from '@/lib/learningPaths';

export function LearningPathGuide() {
  return (
    <div className="mb-8 grid gap-4 md:grid-cols-2">
      {LEARNING_PATHS.map((path) => (
        <div
          key={path.id}
          className="rounded-2xl border-2 border-kid-blue/30 bg-white p-5 shadow-sm"
        >
          <h2 className="mb-1 font-bold text-gray-800">{path.title}</h2>
          <p className="mb-3 text-sm text-gray-600">{path.description}</p>
          <ol className="flex flex-wrap gap-2">
            {path.lessonIds.map((lessonId, index) => (
              <li key={lessonId}>
                <Link
                  href={`/lessons/${lessonId}`}
                  className="inline-flex items-center gap-1 rounded-full bg-kid-blue/10 px-3 py-1 text-sm font-medium text-kid-blue hover:bg-kid-blue/20"
                >
                  <span className="text-xs text-gray-400">{index + 1}.</span>
                  {LESSON_SHORT_LABELS[lessonId] ?? lessonId}
                </Link>
              </li>
            ))}
          </ol>
        </div>
      ))}
    </div>
  );
}
