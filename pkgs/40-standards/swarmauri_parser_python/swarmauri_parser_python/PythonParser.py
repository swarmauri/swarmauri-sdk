import ast
from typing import Any, List, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.parsers.ParserBase import ParserBase
from swarmauri_core.documents.IDocument import IDocument

from swarmauri_document_default import Document


@ComponentBase.register_type(ParserBase, "PythonParser")
class PythonParser(ParserBase):
    """
    A parser that processes Python source code to extract structural elements
    such as sync and async functions, classes, and their docstrings.

    This parser utilizes the `ast` module to parse the Python code into an
    abstract syntax tree (AST)
    and then walks the tree to extract relevant information.
    """

    type: Literal["PythonParser"] = "PythonParser"

    def parse(self, data: str | Any) -> List[IDocument]:
        """
        Parses the given Python source code to extract structural elements.

        Args:
            data (Union[str, Any]): The input Python source code as a string.

        Returns:
            List[IDocument]: A list of IDocument objects, each representing a
            structural element
                             extracted from the code along with its metadata.
        """
        if not isinstance(data, str):
            raise ValueError("PythonParser expects a string input.")

        documents: List[IDocument] = []
        tree = ast.parse(data)

        for node in ast.walk(tree):
            if isinstance(
                node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
            ):
                element_name = node.name
                docstring = ast.get_docstring(node)

                # Get the source code snippet
                source_code = ast.get_source_segment(data, node)

                # Create a metadata dictionary
                metadata = {
                    "type": "function"
                    if isinstance(
                        node, (ast.FunctionDef, ast.AsyncFunctionDef)
                    )
                    else "class",
                    "name": element_name,
                    "docstring": docstring,
                    "source_code": source_code,
                }

                # Create a Document for each structural element
                document = Document(content=docstring or "", metadata=metadata)
                documents.append(document)

        return documents
