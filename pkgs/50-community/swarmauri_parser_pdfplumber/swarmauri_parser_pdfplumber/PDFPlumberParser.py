from io import BytesIO
from pathlib import Path
from typing import Literal

import pdfplumber
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase
from swarmauri_document_default import Document


@ComponentBase.register_type(ParserBase, "PDFPlumberParser")
class PDFPlumberParser(ParserBase):
    """Extract the text of each PDF page using pdfplumber."""

    type: Literal["PDFPlumberParser"] = "PDFPlumberParser"

    def parse(self, data: str | Path | bytes) -> list[Document]:
        """Read a local path or PDF bytes and return one document per page.

        Page numbers start at one. A page without selectable text, such as a
        scan, returns a document with empty content.
        """
        source = BytesIO(data) if isinstance(data, bytes) else Path(data)
        documents = []
        with pdfplumber.open(source) as pdf:
            for page in pdf.pages:
                documents.append(
                    Document(
                        content=page.extract_text(),
                        metadata={"page_number": page.page_number},
                    )
                )
                # Release the cached layout before reading the next page.
                page.close()
        return documents
