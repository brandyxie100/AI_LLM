import { API_BASE_URL, DEFAULT_HEADERS } from '@/lib/constants';

export interface ChainTraceStep {
  step: string;
  label: string;
  input_data: string;
  output_data: string;
  duration_ms: number;
  token_usage?: number | null;
  explanation?: string;
}

export interface LessonExercise {
  id: string;
  title: string;
  description: string;
  game_type: string | null;
  code_snippet_ids?: string[];
}

export interface CodeSnippet {
  id: string;
  title: string;
  chapter: string;
  lesson_id: string;
  source_file: string;
  language: string;
  code: string;
  explanation: string;
  doc_links: Array<{ title: string; url: string }>;
}

export interface Lesson {
  id: string;
  course_id: string;
  module: string;
  title: string;
  summary: string;
  order_index: number;
  exercises: LessonExercise[];
  code_snippets?: CodeSnippet[];
}

export interface NamingMasterResult {
  names: string[];
  formatted_prompt: string;
  raw_llm_output: string;
  trace: ChainTraceStep[];
  used_mock: boolean;
  llm_provider?: string | null;
}

export interface ParserFixItResult {
  names: string[];
  raw_output: string;
  normalized_text: string;
  strategy: string;
  trace: ChainTraceStep[];
}

export type LlmEventMode =
  | 'invoke'
  | 'stream'
  | 'batch'
  | 'astream_events'
  | 'structured';

export interface LlmEventRecord {
  event: string;
  name: string;
  data: Record<string, unknown>;
}

export interface LlmEventsRunResult {
  mode: LlmEventMode;
  used_mock: boolean;
  llm_provider?: string | null;
  answer?: string | null;
  chunks?: string[] | null;
  answers?: string[] | null;
  events?: LlmEventRecord[] | null;
  structured_output?: Record<string, unknown> | null;
  trace: ChainTraceStep[];
}

export interface RetrievalEvidence {
  chunk_id: string;
  content: string;
  score: number;
  document_title: string;
}

export interface RagQueryResult {
  answer: string;
  question: string;
  evidence: RetrievalEvidence[];
  trace: ChainTraceStep[];
  used_mock: boolean;
  llm_provider?: string | null;
  used_mock_embeddings?: boolean;
}

export interface ToolCallRecord {
  name: string;
  input: string;
  output: string;
}

export interface RagAgentChatResult {
  answer: string;
  message: string;
  tool_calls: ToolCallRecord[];
  trace: ChainTraceStep[];
  used_mock: boolean;
  llm_provider?: string | null;
}

export type SemanticSearchMode = 'semantic' | 'keyword' | 'both';

export interface SemanticSearchResult {
  query: string;
  semantic_results: RetrievalEvidence[];
  keyword_results: RetrievalEvidence[];
  used_mock_embeddings: boolean;
  trace: ChainTraceStep[];
}

export interface ProgressRecord {
  id: string;
  student_id: string;
  lesson_id: string;
  completed: boolean;
  best_score: number;
  attempts_count: number;
  time_spent_seconds: number;
}

export interface TeacherDashboard {
  tenant_id: string;
  total_students: number;
  completed_lessons: number;
  average_score: number;
  records: ProgressRecord[];
}

async function request<T>(path: string, init?: RequestInit): Promise<T> {
  const response = await fetch(`${API_BASE_URL}${path}`, {
    ...init,
    headers: {
      ...DEFAULT_HEADERS,
      ...(init?.headers ?? {}),
    },
  });
  if (!response.ok) {
    const detail = await response.text();
    throw new Error(detail || `Request failed: ${response.status}`);
  }
  return response.json() as Promise<T>;
}

export function fetchLessons(): Promise<Lesson[]> {
  return request<Lesson[]>('/api/v1/lessons');
}

export function fetchLesson(id: string): Promise<Lesson> {
  return request<Lesson>(`/api/v1/lessons/${id}`);
}

export function runNamingMaster(body: {
  country: string;
  boy_example: string;
  girl_example: string;
}): Promise<NamingMasterResult> {
  return request<NamingMasterResult>('/api/v1/ai/naming-master', {
    method: 'POST',
    body: JSON.stringify(body),
  });
}

export function runParserFixIt(rawOutput: string): Promise<ParserFixItResult> {
  return request<ParserFixItResult>('/api/v1/ai/parser/fix', {
    method: 'POST',
    body: JSON.stringify({ raw_output: rawOutput }),
  });
}

export function runLlmEvents(body: {
  mode: LlmEventMode;
  question: string;
  questions?: string[];
}): Promise<LlmEventsRunResult> {
  return request<LlmEventsRunResult>('/api/v1/ai/events/run', {
    method: 'POST',
    body: JSON.stringify(body),
  });
}

export function runSemanticSearch(body: {
  query: string;
  mode?: SemanticSearchMode;
}): Promise<SemanticSearchResult> {
  return request<SemanticSearchResult>('/api/v1/ai/semantic-search', {
    method: 'POST',
    body: JSON.stringify(body),
  });
}

export function runRagQuery(question: string): Promise<RagQueryResult> {
  return request<RagQueryResult>('/api/v1/ai/rag/query', {
    method: 'POST',
    body: JSON.stringify({ question }),
  });
}

export function runRagAgentChat(message: string): Promise<RagAgentChatResult> {
  return request<RagAgentChatResult>('/api/v1/ai/rag-agent/chat', {
    method: 'POST',
    body: JSON.stringify({ message }),
  });
}

export function submitAttempt(body: {
  student_id: string;
  lesson_id: string;
  exercise_id: string;
  score: number;
  is_correct: boolean;
  response_payload?: Record<string, unknown>;
  time_spent_seconds?: number;
}): Promise<ProgressRecord> {
  return request<ProgressRecord>('/api/v1/learning/attempts', {
    method: 'POST',
    body: JSON.stringify(body),
  });
}

export function fetchTeacherDashboard(): Promise<TeacherDashboard> {
  return request<TeacherDashboard>('/api/v1/learning/teacher/dashboard', {
    headers: {
      ...DEFAULT_HEADERS,
      'X-User-Role': 'teacher',
    },
  });
}

export function fetchAllCodeSnippets(): Promise<CodeSnippet[]> {
  return request<CodeSnippet[]>('/api/v1/code-snippets');
}
