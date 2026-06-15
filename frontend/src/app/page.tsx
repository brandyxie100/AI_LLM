import Link from 'next/link';

export default function HomePage() {
  return (
    <div className="text-center">
      <div className="mb-6 text-6xl">🤖✨</div>
      <h1 className="mb-4 text-4xl font-bold text-gray-800">欢迎来到小小AI探险家！</h1>
      <p className="mx-auto mb-8 max-w-2xl text-lg text-gray-600">
        在这里，你会用游戏和动画学习大语言模型、LangChain 链和 RAG 检索。
        每一课都短小有趣，适合小学生！
      </p>
      <div className="flex flex-wrap justify-center gap-4">
        <Link
          href="/lessons"
          className="rounded-2xl bg-kid-blue px-8 py-4 text-lg font-bold text-white shadow-lg hover:opacity-90"
        >
          开始探险 🚀
        </Link>
        <Link
          href="/teacher"
          className="rounded-2xl border-2 border-kid-green bg-white px-8 py-4 text-lg font-bold text-kid-green shadow hover:bg-green-50"
        >
          教师面板 👩‍🏫
        </Link>
      </div>
      <div className="mt-12 grid gap-4 md:grid-cols-3">
        {[
          { emoji: '🤖', title: '认识 AI', desc: '大语言模型像读过很多书的助手' },
          { emoji: '🔗', title: 'LangChain 链', desc: '把提示词、模型、解析器串起来' },
          { emoji: '🔍', title: 'RAG 检索', desc: '先查资料再回答，像开卷考试' },
        ].map((item) => (
          <div key={item.title} className="rounded-2xl bg-white/80 p-6 shadow">
            <div className="mb-2 text-4xl">{item.emoji}</div>
            <h2 className="font-bold">{item.title}</h2>
            <p className="text-sm text-gray-600">{item.desc}</p>
          </div>
        ))}
      </div>
    </div>
  );
}
