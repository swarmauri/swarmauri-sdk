from typing import Any, List, Literal, Optional

from swarmauri_base.chunkers.ChunkerBase import ChunkerBase
from swarmauri_base.ComponentBase import ComponentBase


@ComponentBase.register_type(ChunkerBase, "MdSnippetChunker")
class MdSnippetChunker(ChunkerBase):
    version: str = "0.1.0.dev1"
    language: Optional[str] = None
    type: Literal["MdSnippetChunker"] = "MdSnippetChunker"

    def chunk_text(self, text: str | Any, *args, **kwargs) -> List[tuple]:
        """Pair closed Markdown fences with their preceding prose.

        Match the first info token literally. Preserve code whitespace,
        excluding the line break separating code from the closing fence.
        Ignore incomplete blocks.
        """
        snippets = []
        lines = text.splitlines(keepends=True)
        previous_end = 0
        marker = ""
        for index, line in enumerate(lines):
            # Escaped and inline fences cannot start a Markdown block.
            candidate = line.lstrip(" ")
            indent = len(line) - len(candidate)
            if indent > 3 or not candidate.startswith(("`", "~")):
                continue

            char = candidate[0]
            rest = candidate.lstrip(char)
            width = len(candidate) - len(rest)
            if width < 3:
                continue

            if not marker:
                if char == "`" and "`" in rest:
                    continue
                marker = char
                minimum = width
                opening = index
                padding = indent
                info = rest.split(maxsplit=1)
                language = info[0] if info else ""
                continue

            if char != marker or width < minimum or rest.strip(" \t\r\n"):
                continue

            if not self.language or self.language == language:
                comment = "".join(lines[previous_end:opening]).strip()
                body = lines[opening + 1 : index]
                if padding:
                    for i, content in enumerate(body):
                        spaces = len(content) - len(content.lstrip(" "))
                        body[i] = content[min(spaces, padding) :]
                if body:
                    body[-1] = body[-1].rstrip("\r\n")
                snippets.append((comment, language, "".join(body)))
            previous_end = index + 1
            marker = ""
        return snippets
