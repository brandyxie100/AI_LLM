'use client';

import { useCallback, useState } from 'react';

import { runRagAgentChat, type RagAgentChatResult } from '@/lib/api';

export function useRagAgent() {
  const [result, setResult] = useState<RagAgentChatResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const chat = useCallback(async (message: string) => {
    setLoading(true);
    setError(null);
    try {
      const data = await runRagAgentChat(message);
      setResult(data);
      return data;
    } catch (err) {
      setError(err instanceof Error ? err.message : '聊天失败');
      return null;
    } finally {
      setLoading(false);
    }
  }, []);

  return { result, loading, error, chat };
}

