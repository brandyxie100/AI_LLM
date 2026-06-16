'use client';

import { useCallback, useState } from 'react';

interface CodeReferencePanelProps {
  snippetId: string;
  title: string;
  code: string;
  explanation: string;
  sourceFile: string;
  docLinks: Array<{ title: string; url: string }>;
}

export function CodeReferencePanel({
  snippetId,
  title,
  code,
  explanation,
  sourceFile,
  docLinks,
}: CodeReferencePanelProps) {
  const [copied, setCopied] = useState(false);

  const handleCopy = useCallback(async () => {
    await navigator.clipboard.writeText(code);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }, [code]);

  return (
    <div className="rounded-2xl border-2 border-slate-700 bg-slate-900 text-slate-100 shadow-lg">
      <div className="flex flex-wrap items-center justify-between gap-2 border-b border-slate-700 px-4 py-3">
        <div>
          <span className="mr-2 rounded bg-kid-purple/30 px-2 py-0.5 text-xs font-bold text-kid-purple">
            §{snippetId}
          </span>
          <span className="font-bold">{title}</span>
        </div>
        <button
          type="button"
          onClick={() => void handleCopy()}
          className="rounded-lg bg-slate-700 px-3 py-1 text-xs font-medium hover:bg-slate-600"
        >
          {copied ? '已复制 ✓' : '复制代码'}
        </button>
      </div>
      <p className="border-b border-slate-800 px-4 py-3 text-sm text-slate-300">
        {explanation}
      </p>
      <pre className="overflow-x-auto p-4 text-xs leading-relaxed md:text-sm">
        <code>{code}</code>
      </pre>
      <div className="flex flex-wrap items-center gap-3 border-t border-slate-800 px-4 py-3 text-xs text-slate-400">
        <span>📁 course_code/{sourceFile}</span>
        {docLinks.map((link) => (
          <a
            key={link.url}
            href={link.url}
            target="_blank"
            rel="noopener noreferrer"
            className="text-kid-blue hover:underline"
          >
            {link.title} ↗
          </a>
        ))}
      </div>
    </div>
  );
}

interface CodeReferenceListProps {
  snippets: Array<{
    id: string;
    title: string;
    code: string;
    explanation: string;
    source_file: string;
    doc_links: Array<{ title: string; url: string }>;
  }>;
  filterIds?: string[];
}

export function CodeReferenceList({ snippets, filterIds }: CodeReferenceListProps) {
  const visible = filterIds?.length
    ? snippets.filter((s) => filterIds.includes(s.id))
    : snippets;

  if (visible.length === 0) {
    return null;
  }

  return (
    <div className="space-y-4">
      <h3 className="flex items-center gap-2 text-lg font-bold text-slate-800">
        <span>💻</span> 编程参考（高年级/code track）
      </h3>
      {visible.map((snippet) => (
        <CodeReferencePanel
          key={snippet.id}
          snippetId={snippet.id}
          title={snippet.title}
          code={snippet.code}
          explanation={snippet.explanation}
          sourceFile={snippet.source_file}
          docLinks={snippet.doc_links}
        />
      ))}
    </div>
  );
}
