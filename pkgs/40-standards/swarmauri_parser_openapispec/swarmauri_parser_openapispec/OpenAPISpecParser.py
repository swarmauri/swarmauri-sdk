from typing import Any, List, Literal

import yaml
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase

from swarmauri_document_default import Document

# Path item fields that hold an operation (OpenAPI 3.0).
_OPERATION_METHODS = frozenset(
    {"get", "put", "post", "delete", "options", "head", "patch", "trace"}
)


@ComponentBase.register_type(ParserBase, "OpenAPISpecParser")
class OpenAPISpecParser(ParserBase):
    """
    A parser that processes OpenAPI Specification files (YAML or JSON format)
    and extracts information into structured Document instances.
    This is useful for building documentation, APIs inventory, or analyzing the
    API specification.
    """

    type: Literal["OpenAPISpecParser"] = "OpenAPISpecParser"

    def parse(self, data: str | Any) -> List[Document]:
        """
        Parses an OpenAPI Specification from a YAML or JSON string into a list
        of Document instances.

        Each operation becomes one Document. Path-level fields such as
        "parameters", and "x-" extensions, are skipped. References are not
        resolved.

        Parameters:
        - data (Union[str, Any]): The OpenAPI specification in YAML or JSON
          format as a string.

        Returns:
        - List[IDocument]: A list of Document instances representing the parsed
          information.
        """
        try:
            # Load the OpenAPI spec into a Python dictionary
            spec_dict = yaml.safe_load(data)
        except yaml.YAMLError as e:
            raise ValueError(f"Failed to parse the OpenAPI specification: {e}")

        documents = []
        # Iterate over paths in the OpenAPI spec to extract endpoint
        # information
        for path, path_item in spec_dict.get("paths", {}).items():
            if path.startswith("x-"):
                continue
            for method, operation in path_item.items():
                if method not in _OPERATION_METHODS:
                    continue
                # Create a Document instance for each operation
                content = yaml.dump(operation)
                metadata = {
                    "path": path,
                    "method": method.upper(),
                    "operationId": operation.get("operationId", ""),
                }
                document = Document(content=content, metadata=metadata)
                documents.append(document)

        return documents
