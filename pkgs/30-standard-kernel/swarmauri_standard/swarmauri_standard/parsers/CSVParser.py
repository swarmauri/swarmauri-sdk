import csv
from io import StringIO
from typing import Any, List, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase
from swarmauri_core.documents.IDocument import IDocument

from swarmauri_standard.documents.Document import Document


@ComponentBase.register_type(ParserBase, "CSVParser")
class CSVParser(ParserBase):
    """
    Concrete implementation of IParser for parsing CSV formatted text into
    Document instances.

    The parser can handle input as a CSV formatted string or from a file, with
    each row
    represented as a separate Document. Assumes the first row is the header
    which will
    be used as keys for document metadata.
    """

    type: Literal["CSVParser"] = "CSVParser"

    def parse(self, data: str | Any) -> List[IDocument]:
        """
        Parses the given CSV data into a list of Document instances.

        Parameters:
        - data (Union[str, Any]): The input data to parse, either as a CSV
          string or file path.

        Returns:
        - List[IDocument]: A list of documents parsed from the CSV data.
        """
        # Prepare an in-memory string buffer if the data is provided as a
        # string
        if isinstance(data, str):
            data_stream = StringIO(data)
        else:
            raise ValueError("Data provided is not a valid CSV string")

        # Create a list to hold the parsed documents
        documents: List[IDocument] = []

        # Read CSV content row by row
        reader = csv.DictReader(data_stream)
        for row in reader:
            content = row.get("content", "")
            if "id" in row:
                document = Document(
                    id=row["id"], content=content, metadata=row
                )
            else:
                document = Document(content=content, metadata=row)
            documents.append(document)

        return documents
