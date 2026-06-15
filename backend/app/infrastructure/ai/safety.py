"""Kid-safe content moderation filters."""

BANNED_KEYWORDS: frozenset[str] = frozenset(
    {
        "暴力",
        "色情",
        "赌博",
        "毒品",
        "自杀",
        "杀人",
        "weapon",
        "violence",
        "porn",
    }
)

KID_SYSTEM_PROMPT = (
    "你是一位面向小学生的AI老师。请用简单、友好、积极的中文回答。"
    "避免复杂术语，用生活化的比喻。不要讨论暴力、色情、赌博等不适合儿童的话题。"
)


def check_input_safe(text: str) -> tuple[bool, str]:
    """Return (is_safe, reason) for user input."""
    lowered = text.lower()
    for keyword in BANNED_KEYWORDS:
        if keyword in lowered or keyword in text:
            return False, f"内容包含不适合儿童的关键词：{keyword}"
    return True, ""


def check_output_safe(text: str) -> tuple[bool, str]:
    """Return (is_safe, reason) for LLM output."""
    return check_input_safe(text)


def sanitize_for_kids(text: str) -> str:
    """Return a safe fallback message when content is blocked."""
    is_safe, _ = check_output_safe(text)
    if is_safe:
        return text
    return "抱歉，这个问题不太适合我们的小课堂。让我们换一个有趣的学习话题吧！🌟"
