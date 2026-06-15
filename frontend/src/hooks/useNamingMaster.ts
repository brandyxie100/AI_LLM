'use client';

import { useCallback, useState } from 'react';

import { runNamingMaster, type NamingMasterResult } from '@/lib/api';

export function useNamingMaster() {
  const [result, setResult] = useState<NamingMasterResult | null>(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState<string | null>(null);

  const run = useCallback(
    async (country: string, boyExample: string, girlExample: string) => {
      setLoading(true);
      setError(null);
      try {
        const data = await runNamingMaster({
          country,
          boy_example: boyExample,
          girl_example: girlExample,
        });
        setResult(data);
        return data;
      } catch (err) {
        setError(err instanceof Error ? err.message : '运行失败');
        return null;
      } finally {
        setLoading(false);
      }
    },
    [],
  );

  return { result, loading, error, run };
}
