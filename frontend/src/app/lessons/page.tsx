'use client';

import { useEffect } from 'react';

import { LessonCard } from '@/components/LessonCard';
import { LearningPathGuide } from '@/components/LearningPathGuide';
import { useLessons } from '@/hooks/useLessons';

export default function LessonsPage() {
  const { lessons, loading, error, load } = useLessons();

  useEffect(() => {
    void load();
  }, [load]);

  return (
    <div>
      <h1 className="mb-2 text-3xl font-bold">📚 课程列表</h1>
      <p className="mb-6 text-gray-600">选择一个模块，开始你的 AI 探险！</p>
      <LearningPathGuide />
      {loading && <p>加载中...</p>}
      {error && <p className="text-red-600">{error}</p>}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        {lessons.map((lesson) => (
          <LessonCard key={lesson.id} lesson={lesson} />
        ))}
      </div>
    </div>
  );
}
