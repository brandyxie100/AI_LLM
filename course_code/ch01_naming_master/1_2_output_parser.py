"""1.2 起名大师 — custom CommaSeparatedListOutputParser.

Run: python course_code/ch01_naming_master/1_2_output_parser.py
"""

from langchain_core.output_parsers import BaseOutputParser


class CommaSeparatedListOutputParser(BaseOutputParser):
    """Parse the output of an LLM call to a comma-separated list."""

    def parse(self, text: str) -> list[str]:
        """Parse the output of an LLM call."""
        return text.strip().split(", ")


if __name__ == "__main__":
    result = CommaSeparatedListOutputParser().parse("Hi, how are you today, welcome to our AI class, this is just a test.")
    print(result)




    """
    Example output:
    ['Hi', 'how are you today', 'welcome to our AI class', 'this is just a test.']
    """