import re
from typing import Any, List, Literal, Optional

from swarmauri_base.chunkers.ChunkerBase import ChunkerBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ChunkerBase, "MdSnippetChunker")
class MdSnippetChunker(ChunkerBase):
    version: str = "0.1.0.dev1"
    language: Optional[str] = None
    type: Literal["MdSnippetChunker"] = "MdSnippetChunker"

    def chunk_text(self, text: str | Any, *args, **kwargs) -> List[tuple]:
        """Pair each selected block with its preceding Markdown text."""
        snippets = []
        previous_end = 0
        for match in re.finditer(r"```([^\s`]+)?\s*(.*?)```", text, re.DOTALL):
            language = match.group(1) or ""
            if not self.language or language == self.language:
                comment = text[previous_end : match.start()].strip()
                snippets.append((comment, language, match.group(2).strip()))
            previous_end = match.end()
        return snippets
