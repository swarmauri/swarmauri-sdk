import re
from typing import Any, List, Literal

from swarmauri_base.chunkers.ChunkerBase import ChunkerBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ChunkerBase, "SentenceChunker")
class SentenceChunker(ChunkerBase):
    """
    A simple implementation of the ChunkerBase to chunk text into sentences.

    This class uses basic punctuation marks (., !, and ?) as indicators for
    sentence boundaries.
    """

    type: Literal["SentenceChunker"] = "SentenceChunker"

    def chunk_text(self, text: str, *args: Any, **kwargs: Any) -> List[str]:
        """
        Chunks the given text into sentences using basic punctuation.

        Args:
            text (str): The input text to be chunked into sentences.

        Returns:
            List[str]: A list of sentence chunks.
        """
        # Split on terminal punctuation followed by whitespace, allowing a
        # straight or curly closing quote in between. Abbreviation guards are
        # also applied through the closing quote so “U.S.” does not start a
        # new sentence; separate fixed-width lookbehind branches keep Python's
        # re happy.
        sentence_pattern = (
            r"(?<!\w\.\w.)(?<![A-Z][a-z]\.)"
            r"(?<!\w\.\w.[\"”])(?<![A-Z][a-z]\.[\"”])"
            r"(?<=[.!?][\"”])\s"
            r"|(?<!\w\.\w.)(?<![A-Z][a-z]\.)(?<=[.!?])\s"
        )
        sentences = re.split(sentence_pattern, text)

        # Filter out any empty or whitespace-only strings that may have
        # resulted from the split operation
        sentences = [
            sentence.strip() for sentence in sentences if sentence.strip()
        ]

        return sentences
