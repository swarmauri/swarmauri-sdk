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
    """

    version: str = "0.1.0.dev13"
    delimiters: List[Annotated[str, Field(min_length=1)]] = Field(
        default=[".", "!", "?"], min_length=1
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
        delimiter_pattern = f"({'|'.join(map(re.escape, delimiters))})"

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
