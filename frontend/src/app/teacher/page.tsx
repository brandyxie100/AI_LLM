'use client';

import { useEffect, useState } from 'react';

import { fetchTeacherDashboard, type TeacherDashboard } from '@/lib/api';

const LESSON_TITLES: Record<string, string> = {
  'lesson-llm-basics': '第一课：认识AI小助手',
  'lesson-naming-master': '第二课：起名大师 2.0',
  'lesson-intro-rag': '第三课：RAG 寻宝记',
  'lesson-llm-providers': '第四课：多模型接入',
  'lesson-langchain-events': '第五课：事件标签与结构化输出',
  'lesson-semantic-search': '第六课：语义搜索',
  'lesson-rag-agent': '第七课：RAG Agent',
};

export default function TeacherDashboardPage() {
  const [dashboard, setDashboard] = useState<TeacherDashboard | null>(null);
  const [error, setError] = useState<string | null>(null);

  useEffect(() => {
    fetchTeacherDashboard()
      .then(setDashboard)
      .catch((err: Error) => setError(err.message));
  }, []);

  if (error) {
    return <p className="text-red-600">{error}</p>;
  }

  if (!dashboard) {
    return <p>加载教师面板...</p>;
  }

  return (
    <div>
      <h1 className="mb-2 text-3xl font-bold">👩‍🏫 教师面板</h1>
      <p className="mb-8 text-gray-600">查看学生学习进度和完成情况</p>

      <div className="mb-8 grid gap-4 md:grid-cols-3">
        <div className="rounded-2xl bg-white p-6 shadow">
          <div className="text-3xl font-bold text-kid-blue">{dashboard.total_students}</div>
          <div className="text-sm text-gray-600">学生人数</div>
        </div>
        <div className="rounded-2xl bg-white p-6 shadow">
          <div className="text-3xl font-bold text-kid-green">{dashboard.completed_lessons}</div>
          <div className="text-sm text-gray-600">已完成课时</div>
        </div>
        <div className="rounded-2xl bg-white p-6 shadow">
          <div className="text-3xl font-bold text-kid-purple">{dashboard.average_score}</div>
          <div className="text-sm text-gray-600">平均得分</div>
        </div>
      </div>

      <div className="overflow-hidden rounded-2xl bg-white shadow">
        <table className="w-full text-left text-sm">
          <thead className="bg-gray-50">
            <tr>
              <th className="p-4">学生</th>
              <th className="p-4">课程</th>
              <th className="p-4">完成</th>
              <th className="p-4">最高分</th>
              <th className="p-4">尝试次数</th>
              <th className="p-4">用时(秒)</th>
            </tr>
          </thead>
          <tbody>
            {dashboard.records.map((record) => (
              <tr key={record.id} className="border-t">
                <td className="p-4">{record.student_id}</td>
                <td className="p-4">{LESSON_TITLES[record.lesson_id] ?? record.lesson_id}</td>
                <td className="p-4">{record.completed ? '✅' : '⏳'}</td>
                <td className="p-4">{record.best_score}</td>
                <td className="p-4">{record.attempts_count}</td>
                <td className="p-4">{record.time_spent_seconds}</td>
              </tr>
            ))}
          </tbody>
        </table>
        {dashboard.records.length === 0 && (
          <p className="p-8 text-center text-gray-500">
            暂无数据。运行 <code className="rounded bg-gray-100 px-1">make seed</code> 或让学生完成课程。
          </p>
        )}
      </div>
    </div>
  );
}
