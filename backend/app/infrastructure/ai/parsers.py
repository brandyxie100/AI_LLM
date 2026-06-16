"""Comma-separated list output parser (LangChain-style)."""

import re
from dataclasses import dataclass, field

from langchain_core.output_parsers import BaseOutputParser

NAME_PREFIX_PATTERN = re.compile(
    r"^(?:名字|名称|names?|name)\s*[:：]\s*",
    re.IGNORECASE,
)
NARRATIVE_NAME_PATTERN = re.compile(r"叫([^,，、\s]+)")


@dataclass
class ParserPipelineStep:
    """One step in the messy-name parsing pipeline."""

    step: str
    label: str
    explanation: str
    input_data: str
    output_data: str


@dataclass
class MessyNameParseResult:
    """Result from the educational messy-name parsing pipeline."""

    names: list[str]
    normalized_text: str
    strategy: str
    steps: list[ParserPipelineStep] = field(default_factory=list)


def dedupe_preserve_order(items: list[str]) -> list[str]:
    """Remove duplicates while keeping first occurrence order."""
    seen: set[str] = set()
    unique: list[str] = []
    for item in items:
        if item not in seen:
            seen.add(item)
            unique.append(item)
    return unique


def detect_name_output_strategy(text: str) -> str:
    """Detect whether messy LLM output is narrative, labeled list, or plain list."""
    stripped = text.strip()
    if NAME_PREFIX_PATTERN.match(stripped) or stripped.startswith(("名字", "名称")):
        return "labeled_list"
    if "叫" in stripped and stripped.count(",") + stripped.count("，") <= 3:
        return "narrative"
    return "plain_list"


def normalize_messy_llm_output(text: str) -> str:
    """Strip common LLM noise and normalize separators before comma split."""
    cleaned = text.strip()
    if not cleaned:
        return ""

    if (
        (cleaned.startswith('"') and cleaned.endswith('"'))
        or (cleaned.startswith("'") and cleaned.endswith("'"))
        or (cleaned.startswith("「") and cleaned.endswith("」"))
    ):
        cleaned = cleaned[1:-1].strip()

    cleaned = cleaned.replace("，", ",").replace("、", ",")
    cleaned = NAME_PREFIX_PATTERN.sub("", cleaned)
    cleaned = re.sub(r"\s*,\s*", ", ", cleaned)
    return cleaned.strip(" ,")


def parse_messy_name_output(text: str) -> MessyNameParseResult:
    """Run a multi-step pipeline that explains how OutputParser fixes messy LLM text."""
    steps: list[ParserPipelineStep] = []
    raw = text.strip()

    strategy = detect_name_output_strategy(raw)
    strategy_labels = {
        "narrative": "叙述型（名字藏在句子里）",
        "labeled_list": "带标签列表（如「名字：…」）",
        "plain_list": "普通逗号分隔列表",
    }
    steps.append(
        ParserPipelineStep(
            step="detect",
            label="① 识别输出类型 Detect",
            explanation=(
                "OutputParser 先看 AI 输出是哪种「乱法」："
                "叙述句、带标签列表，还是普通逗号列表。"
                f"当前判断：{strategy_labels[strategy]}。"
            ),
            input_data=raw,
            output_data=strategy_labels[strategy],
        )
    )

    normalized = normalize_messy_llm_output(raw)
    steps.append(
        ParserPipelineStep(
            step="normalize",
            label="② 文本清理 Normalize",
            explanation=(
                "统一标点（，→,）、去掉「名字：」等前缀、"
                "修剪首尾空格，让后续规则更好处理。"
            ),
            input_data=raw,
            output_data=normalized or "(空)",
        )
    )

    if strategy == "narrative":
        candidates = [match.strip() for match in NARRATIVE_NAME_PATTERN.findall(raw)]
        steps.append(
            ParserPipelineStep(
                step="extract",
                label="③ 规则提取 Extract",
                explanation=(
                    "叙述型输出不能简单按逗号切分（会得到整句片段）。"
                    "改用正则 `叫(名字)` 逐个「抠」出真正的人名。"
                ),
                input_data=raw,
                output_data=str(candidates),
            )
        )
    else:
        candidates = [part.strip() for part in normalized.split(",") if part.strip()]
        steps.append(
            ParserPipelineStep(
                step="extract",
                label="③ 逗号分割 Split",
                explanation="清理后的文本按逗号切分，得到候选名字列表。",
                input_data=normalized or raw,
                output_data=str(candidates),
            )
        )

    names = candidates
    if len(candidates) != len(set(candidates)):
        names = dedupe_preserve_order(candidates)
        steps.append(
            ParserPipelineStep(
                step="dedupe",
                label="④ 去重 Dedupe",
                explanation=(
                    "AI 有时会重复输出相同名字。"
                    "去重保留首次出现顺序，避免列表膨胀。"
                ),
                input_data=str(candidates),
                output_data=str(names),
            )
        )

    steps.append(
        ParserPipelineStep(
            step="validate",
            label="⑤ 验证结果 Validate",
            explanation=(
                f"最终得到 {len(names)} 个名字。"
                "程序可直接使用 Python list，无需再手工处理字符串。"
            ),
            input_data=str(candidates),
            output_data=str(names),
        )
    )

    return MessyNameParseResult(
        names=names,
        normalized_text=normalized,
        strategy=strategy,
        steps=steps,
    )


class CommaSeparatedListOutputParser(BaseOutputParser[list[str]]):
    """Parse LLM output into a comma-separated list of strings."""

    def parse(self, text: str) -> list[str]:
        """Split on commas and strip whitespace after normalizing messy output."""
        cleaned = normalize_messy_llm_output(text)
        if not cleaned:
            return []
        parts = [p.strip() for p in cleaned.split(",")]
        return [p for p in parts if p]

    @property
    def _type(self) -> str:
        return "comma_separated_list"
