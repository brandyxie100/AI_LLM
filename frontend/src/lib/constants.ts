export const API_BASE_URL =
  process.env.NEXT_PUBLIC_API_URL ?? 'http://localhost:8000';

export const DEMO_TENANT_ID = 'demo-tenant-001';
export const DEMO_STUDENT_ID = 'student-demo-1';

export const DEFAULT_HEADERS: Record<string, string> = {
  'Content-Type': 'application/json',
  'X-Tenant-Id': DEMO_TENANT_ID,
};
