import { render, screen } from '@testing-library/react';

import { LessonCard } from '@/components/LessonCard';

describe('LessonCard', () => {
  it('should render lesson title when lesson is provided', () => {
    render(
      <LessonCard
        lesson={{
          id: 'lesson-1',
          course_id: 'course-1',
          module: 'llm_basics',
          title: '测试课程',
          summary: '测试摘要',
          order_index: 1,
          exercises: [],
        }}
      />,
    );
    expect(screen.getByText('测试课程')).toBeInTheDocument();
  });
});
