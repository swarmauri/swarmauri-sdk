import re
from typing import Any, List, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase

from swarmauri_document_default import Document


_SCHEME = re.compile(r"https?://", re.IGNORECASE | re.ASCII)
_CLOSERS = {"(": ")", "[": "]", "{": "}"}


@ComponentBase.register_type(ParserBase, "URLExtractorParser")
class URLExtractorParser(ParserBase):
    """
    A concrete implementation of IParser that extracts URLs from text.

    This parser scans the input text for any URLs and creates separate
    documents for each extracted URL. It utilizes regular expressions
    to identify URLs within the given text.
    """

    type: Literal["URLExtractorParser"] = "URLExtractorParser"

    def parse(self, data: str | Any) -> List[Document]:
        """
        Parse input data (string) and extract URLs, each URL is then
        represented as a document.

        Parameters:
        - data (Union[str, Any]): The input data to be parsed for URLs.

        Returns:
        - List[IDocument]: A list of documents, each representing an extracted
          URL.
        """
        if not isinstance(data, str):
            raise ValueError(
                "URLExtractorParser expects input data to be of type str."
            )

        documents = []
        start = 0
        while match := _SCHEME.search(data, start):
            end = match.end()
            # Stop at the first enclosing delimiter so adjacent Markdown
            # links remain separate. Each character is scanned only once.
            expected = []
            while end < len(data):
                char = data[end]
                if char.isspace() or char in "<>\"'`":
                    break
                if char in _CLOSERS:
                    expected.append(_CLOSERS[char])
                elif char in ")]}":
                    if not expected or expected.pop() != char:
                        break
                end += 1

            url = data[match.start() : end].rstrip(".,;:!?")
            if len(url) > len(match.group()):
                documents.append(
                    Document(content=url, metadata={"source": "URLExtractor"})
                )
            start = end

        return documents
