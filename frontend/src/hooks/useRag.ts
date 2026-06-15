'use client';

import { useCallback, useState } from 'react';

import { runRagQuery, type RagQueryResult } from '@/lib/api';

export function useRag() {
  const [result, setResult] = useState<RagQueryResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const query = useCallback(async (question: string) => {
    setLoading(true);
    setError(null);
    try {
      const data = await runRagQuery(question);
      setResult(data);
      return data;
    } catch (err) {
      setError(err instanceof Error ? err.message : '查询失败');
      return null;
    } finally {
      setLoading(false);
    }
  }, []);

  return { result, loading, error, query };
}
