from typing import List, Literal

from pydantic import Field

from swarmauri_base.chunkers.ChunkerBase import ChunkerBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ChunkerBase, "SlidingWindowChunker")
class SlidingWindowChunker(ChunkerBase):
    """
    A concrete implementation of ChunkerBase that uses sliding window technique
    to break the text into chunks.
    """

    window_size: int = Field(default=256, gt=0, strict=True)
    step_size: int = Field(default=256, gt=0, strict=True)
    overlap: bool = False
    type: Literal["SlidingWindowChunker"] = "SlidingWindowChunker"

    def chunk_text(self, text: str, *args, **kwargs) -> List[str]:
        """
        Splits the input text into chunks based on the sliding window
        technique.

        Both ``window_size`` and ``step_size`` must be positive integers
        counting whitespace-separated words. When ``overlap`` is True, consecutive
        windows advance by ``step_size`` words; otherwise each window
        advances by ``window_size`` words so consecutive chunks do not
        overlap. Only full windows are emitted: a trailing partial window
        with fewer words than ``window_size`` is dropped.

        Example:
            >>> SlidingWindowChunker(window_size=2).chunk_text("one two three")
            ['one two']

        Parameters:
        - text (str): The input text to be chunked.

        Returns:
        - List[str]: A list of text chunks.
        """
        step_size = (
            self.step_size if self.overlap else self.window_size
        )  # Non-overlapping if window size equals step size.

        # Tokenization by whitespaces. More sophisticated tokenization might be
        # necessary.
        words = text.split()
        chunks = []

        for i in range(0, len(words) - self.window_size + 1, step_size):
            chunk = " ".join(words[i : i + self.window_size])
            chunks.append(chunk)

        return chunks
