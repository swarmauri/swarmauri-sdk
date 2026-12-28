from pathlib import Path
from typing import Literal

from camelot.io import read_pdf
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase
from swarmauri_document_default import Document


@ComponentBase.register_type(ParserBase, "CamelotPDFParser")
class CamelotPDFParser(ParserBase):
    """Extract ruled tables from text-based PDFs using Camelot."""

    type: Literal["CamelotPDFParser"] = "CamelotPDFParser"

    def parse(self, data: str | Path | bytes) -> list[Document]:
        """Read a local path or PDF bytes and return one document per table.

        Tables are numbered from zero across the file. Page numbers start
        at one. A PDF without detected tables returns an empty list.
        """
        source = (
            data
            if isinstance(data, bytes)
            else Path(data).resolve(strict=True)
        )
        tables = read_pdf(source, pages="all", flavor="lattice")
        return [
            Document(
                content=table.df.to_string(index=False, header=False),
                metadata={"table_number": number, "page_number": table.page},
            )
            for number, table in enumerate(tables)
        ]
