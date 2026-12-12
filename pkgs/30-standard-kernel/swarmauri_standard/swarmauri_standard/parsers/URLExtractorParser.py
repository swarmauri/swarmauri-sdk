import re
from typing import Any, List, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase

from swarmauri_standard.documents.Document import Document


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

        # Match the complete URL (scheme, host, port, path, query, fragment),
        # stopping at whitespace or quoting/bracket characters.
        url_regex = r"https?://[^\s<>\"']+"

        # Find all matches in the text, dropping trailing sentence punctuation
        # and closing brackets that have no matching opener in the URL.
        urls = [self._trim_url(url) for url in re.findall(url_regex, data)]

        # Create a document for each extracted URL
        documents = [
            Document(content=url, metadata={"source": "URLExtractor"})
            for i, url in enumerate(urls)
        ]

        return documents

    @staticmethod
    def _trim_url(url: str) -> str:
        """
        Remove trailing sentence punctuation and unbalanced closing brackets
        from a matched URL. Balanced brackets (e.g. ``.../Foo_(bar)``) are kept.
        """
        openers = {")": "(", "]": "[", "}": "{"}
        url = url.rstrip(".,;:!?")
        while url and url[-1] in openers:
            closer = url[-1]
            if url.count(closer) > url.count(openers[closer]):
                url = url[:-1].rstrip(".,;:!?")
            else:
                break
        return url
