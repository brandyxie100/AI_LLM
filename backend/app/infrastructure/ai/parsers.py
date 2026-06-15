"""Comma-separated list output parser (LangChain-style)."""

from langchain_core.output_parsers import BaseOutputParser


class CommaSeparatedListOutputParser(BaseOutputParser[list[str]]):
    """Parse LLM output into a comma-separated list of strings."""

    def parse(self, text: str) -> list[str]:
        """Split on commas and strip whitespace."""
        cleaned = text.strip()
        if not cleaned:
            return []
        parts = [p.strip() for p in cleaned.split(",")]
        return [p for p in parts if p]

    @property
    def _type(self) -> str:
        return "comma_separated_list"
