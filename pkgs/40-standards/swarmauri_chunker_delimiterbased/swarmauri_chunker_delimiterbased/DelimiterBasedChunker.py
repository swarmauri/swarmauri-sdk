import re
from typing import Annotated, Any, List, Literal

from pydantic import Field

from swarmauri_base.chunkers.ChunkerBase import ChunkerBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ChunkerBase, "DelimiterBasedChunker")
class DelimiterBasedChunker(ChunkerBase):
    """
    A concrete implementation of IChunker that splits text into chunks based on
    specified delimiters. Provide at least one delimiter. Each delimiter must
    be a nonempty literal string.

    Attributes:
        delimiters: Literal strings that end a chunk. Longer delimiters are
            matched before shorter ones.
        skip_escaped_delimiters: When ``True``, a delimiter immediately
            preceded by an odd number of consecutive backslashes does not
            split the text, while an even number (including zero) does.
            An escaped multi-character delimiter is consumed whole, and the
            original backslashes are kept in the output. Defaults to
            ``False``, which splits on every delimiter occurrence.
    """

    version: str = "0.1.0.dev13"
    delimiters: List[Annotated[str, Field(min_length=1)]] = Field(
        default=[".", "!", "?"], min_length=1
    )
    skip_escaped_delimiters: bool = Field(
        default=False,
        description=(
            "Do not split on delimiters preceded by an odd number of "
            "backslashes."
        ),
    )
    type: Literal["DelimiterBasedChunker"] = "DelimiterBasedChunker"

    def chunk_text(
        self, text: str | Any, *args: Any, **kwargs: Any
    ) -> List[str]:
        """
        Chunks the given text based on the delimiters specified during
        initialization.

        Parameters:
        - text (Union[str, Any]): The input text to be chunked.

        Returns:
        - List[str]: A list of text chunks split based on the specified
          delimiters.
        """
        # Try longer delimiters first so a delimiter that starts with a shorter
        # one (for example "..." and ".") is matched whole.
        delimiters = sorted(self.delimiters, key=len, reverse=True)
        alternatives = "|".join(map(re.escape, delimiters))

        if self.skip_escaped_delimiters:
            return self._chunk_skipping_escaped(text, alternatives)

        delimiter_pattern = f"({alternatives})"

        # Split the text based on the delimiter pattern, including the
        # delimiters in the result
        chunks = re.split(delimiter_pattern, text)

        # Combine delimiters with the preceding text chunk since re.split()
        # separates them
        combined_chunks = []
        for i in range(
            0, len(chunks), 2
        ):  # Step by 2 to process text chunk with its following delimiter
            combined_chunks.append(
                chunks[i] + (chunks[i + 1] if i + 1 < len(chunks) else "")
            )

        # Remove whitespace and drop empty or whitespace-only chunks left
        # over from empty input or trailing delimiters
        combined_chunks = [chunk.strip() for chunk in combined_chunks]
        return [chunk for chunk in combined_chunks if chunk]

    @staticmethod
    def _chunk_skipping_escaped(text: str, alternatives: str) -> List[str]:
        """Split ``text`` on delimiters that are not backslash-escaped."""
        # Match the plain longest-first alternation, then count the backslashes
        # immediately before each match. The delimiter is escaped when that
        # count is odd; it is still consumed whole so that its characters
        # cannot start a shorter delimiter. The backward scan never crosses the
        # end of the previous match, keeping the total work linear.
        pattern = re.compile(alternatives)
        chunks = []
        start = 0
        previous_end = 0
        for match in pattern.finditer(text):
            position = match.start()
            while position > previous_end and text[position - 1] == "\\":
                position -= 1
            if (match.start() - position) % 2 == 0:
                chunks.append(text[start : match.end()])
                start = match.end()
            previous_end = match.end()
        chunks.append(text[start:])

        chunks = [chunk.strip() for chunk in chunks]
        return [chunk for chunk in chunks if chunk]
