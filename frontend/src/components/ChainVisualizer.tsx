import type { ChainTraceStep } from '@/lib/api';

interface ChainVisualizerProps {
  trace: ChainTraceStep[];
}

const STEP_COLORS: Record<string, string> = {
  prompt: 'bg-kid-blue',
  llm: 'bg-kid-purple',
  parser: 'bg-kid-pink',
  retrieve: 'bg-kid-yellow',
  generate: 'bg-kid-green',
  agent: 'bg-indigo-600',
  tool: 'bg-slate-700',
  detect: 'bg-orange-400',
  normalize: 'bg-sky-500',
  extract: 'bg-violet-500',
  dedupe: 'bg-teal-500',
  embed: 'bg-indigo-500',
  semantic: 'bg-teal-500',
  keyword: 'bg-orange-400',
  validate: 'bg-kid-green',
};

export function ChainVisualizer({ trace }: ChainVisualizerProps) {
  if (trace.length === 0) {
    return null;
  }

  return (
    <div className="space-y-4">
      <h3 className="text-lg font-bold text-gray-800">🔗 LangChain 链路可视化</h3>
      <div className="flex flex-col gap-3 md:flex-row md:flex-wrap">
        {trace.map((step, index) => (
          <div key={`${step.step}-${index}`} className="flex items-stretch gap-2">
            <div
              className={`min-w-[200px] flex-1 rounded-2xl p-4 text-white shadow-lg ${
                STEP_COLORS[step.step] ?? 'bg-gray-500'
              }`}
            >
              <div className="mb-1 text-xs opacity-80">步骤 {index + 1}</div>
              <div className="mb-2 font-bold">{step.label}</div>
              {step.explanation && (
                <p className="mb-2 text-xs leading-relaxed opacity-90">{step.explanation}</p>
              )}
              <div className="mb-1 text-xs opacity-90">输入</div>
              <div className="mb-2 rounded bg-white/20 p-2 text-xs">{step.input_data}</div>
              <div className="mb-1 text-xs opacity-90">输出</div>
              <div className="rounded bg-white/20 p-2 text-xs">{step.output_data}</div>
              <div className="mt-2 text-xs opacity-75">
                {step.duration_ms} ms
                {step.token_usage != null && ` · ${step.token_usage} tokens`}
              </div>
            </div>
            {index < trace.length - 1 && (
              <div className="hidden items-center text-2xl text-kid-purple md:flex">→</div>
            )}
          </div>
        ))}
      </div>
    </div>
  );
}
