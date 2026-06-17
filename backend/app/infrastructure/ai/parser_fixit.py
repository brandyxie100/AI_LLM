"""Parser fix-it service with multi-step educational pipeline."""

from dataclasses import dataclass, field

from app.domain.ai_tutor.value_objects import ChainTraceStep
from app.infrastructure.ai.parsers import parse_messy_name_output
from app.infrastructure.ai.safety import check_input_safe, sanitize_for_kids


@dataclass
class ParserFixItResult:
    """Structured output from parser fix-it."""

    names: list[str]
    raw_output: str
    normalized_text: str
    strategy: str
    trace: list[ChainTraceStep] = field(default_factory=list)


class ParserFixItService:
    """Run OutputParser on messy LLM text with step-by-step visualization."""

    async def parse(self, raw_output: str) -> ParserFixItResult:
        """Normalize and parse messy LLM output into a clean name list."""
        is_safe, reason = check_input_safe(raw_output)
        if not is_safe:
            raise ValueError(reason)

        safe_raw = sanitize_for_kids(raw_output)
        pipeline = parse_messy_name_output(safe_raw)

        trace: list[ChainTraceStep] = []
        for step in pipeline.steps:
            trace.append(
                ChainTraceStep(
                    step=step.step,
                    label=step.label,
                    explanation=step.explanation,
                    input_data=step.input_data,
                    output_data=step.output_data,
                    duration_ms=0,
                )
            )

        return ParserFixItResult(
            names=pipeline.names,
            raw_output=safe_raw,
            normalized_text=pipeline.normalized_text,
            strategy=pipeline.strategy,
            trace=trace,
        )
