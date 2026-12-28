import re
from typing import Any, List, Literal, Pattern

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase

from swarmauri_document_default import Document


@ComponentBase.register_type(ParserBase, "RegExParser")
class RegExParser(ParserBase):
    """
    A parser that uses a regular expression to extract information from text.
    """

    pattern: Pattern = re.compile(r"\d+")
    type: Literal["RegExParser"] = "RegExParser"

    def parse(self, data: str | Any) -> List[Document]:
        """
        Return one document per match in the input text.

        Content is the full match unless the pattern has exactly one capture
        group, in which case it is the captured text. For multiple groups,
        metadata["groups"] lists the captures in order, with None for any
        group that did not participate in the match.
        """
        # Ensure data is a string
        if not isinstance(data, str):
            data = str(data)

        if self.pattern.groups > 1:
            return [
                Document(
                    content=match.group(0),
                    metadata={"groups": list(match.groups())},
                )
                for match in self.pattern.finditer(data)
            ]

        return [
            Document(content=match, metadata={})
            for match in self.pattern.findall(data)
        ]
