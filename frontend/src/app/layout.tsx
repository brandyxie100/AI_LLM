import Link from 'next/link';

import './globals.css';

export const metadata = {
  title: '小小AI探险家',
  description: '用游戏学习大语言模型、LangChain 和 RAG',
};

export default function RootLayout({ children }: { children: React.ReactNode }) {
  return (
    <html lang="zh-CN">
      <body>
        <header className="border-b border-white/50 bg-white/80 backdrop-blur">
          <div className="mx-auto flex max-w-5xl items-center justify-between px-4 py-4">
            <Link href="/" className="text-xl font-bold text-kid-purple">
              🚀 小小AI探险家
            </Link>
            <nav className="flex gap-4 text-sm font-medium">
              <Link href="/lessons" className="hover:text-kid-blue">
                课程
              </Link>
              <Link href="/teacher" className="hover:text-kid-green">
                教师面板
              </Link>
            </nav>
          </div>
        </header>
        <main className="mx-auto max-w-5xl px-4 py-8">{children}</main>
      </body>
    </html>
  );
}
