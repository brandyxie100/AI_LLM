/** Recommended lesson paths — display order only; order_index unchanged. */

export interface LearningPath {
  id: string;
  title: string;
  description: string;
  lessonIds: string[];
}

export const LEARNING_PATHS: LearningPath[] = [
  {
    id: 'game',
    title: '游戏探险路径（8–12 岁）',
    description: '以互动游戏为主，先建立直觉，少看代码。',
    lessonIds: [
      'lesson-llm-basics',
      'lesson-naming-master',
      'lesson-intro-rag',
    ],
  },
  {
    id: 'coder',
    title: '编程参考路径（13+ 岁）',
    description: '按 LangChain Learn 官方顺序：链 → 模型 → 运行时 → 检索 → Agent → 回看 RAG。',
    lessonIds: [
      'lesson-llm-basics',
      'lesson-naming-master',
      'lesson-llm-providers',
      'lesson-langchain-events',
      'lesson-semantic-search',
      'lesson-rag-agent',
      'lesson-intro-rag',
    ],
  },
];

export const LESSON_SHORT_LABELS: Record<string, string> = {
  'lesson-llm-basics': 'L1 认识 AI',
  'lesson-naming-master': 'L2 起名大师',
  'lesson-intro-rag': 'L3 RAG 概念',
  'lesson-llm-providers': 'L4 多模型',
  'lesson-langchain-events': 'L5 运行时',
  'lesson-semantic-search': 'L6 语义搜索',
  'lesson-rag-agent': 'L7 RAG Agent',
};
