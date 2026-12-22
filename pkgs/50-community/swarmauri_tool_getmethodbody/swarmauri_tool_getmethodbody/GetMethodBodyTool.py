"""Locate Python definitions and extract their source without evaluating it."""

import ast
from io import StringIO
from tokenize import OP, generate_tokens
from typing import Any, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_standard.tools.Parameter import Parameter

_Function = ast.FunctionDef | ast.AsyncFunctionDef


class _Definitions(ast.NodeVisitor):
    """Track lexical scope through conditional statements."""

    def __init__(self) -> None:
        self.scope: list[str] = []
        self.functions: list[tuple[str, _Function]] = []

    def _visit_scope(self, node: ast.ClassDef | _Function) -> None:
        self.scope.append(node.name)
        if not isinstance(node, ast.ClassDef):
            self.functions.append((".".join(self.scope), node))
        self.generic_visit(node)
        self.scope.pop()

    visit_ClassDef = visit_FunctionDef = visit_AsyncFunctionDef = _visit_scope


def _extract(source: str, path: str, node: _Function) -> dict[str, Any]:
    """Slice original lines to retain comments and whitespace."""
    lines = StringIO(source, newline="").readlines()
    start = (
        node.decorator_list[0].lineno if node.decorator_list else node.lineno
    )
    end = node.end_lineno or node.lineno
    first = node.body[0]
    # AST offsets count UTF-8 bytes. Tokenizer columns count characters. Stop
    # before the first statement so its own colons cannot be mistaken for the
    # end of a multiline header (including defaults and return annotations).
    first_line = lines[first.lineno - 1]
    column = len(first_line.encode()[: first.col_offset].decode())
    header = (
        "".join(lines[node.lineno - 1 : first.lineno - 1])
        + first_line[:column]
    )
    colon_line = node.lineno
    for token in generate_tokens(StringIO(header, newline=None).readline):
        if token.type == OP and token.string == ":":
            colon_line = node.lineno + token.start[0] - 1
    if colon_line == first.lineno:
        body = first_line[column:] + "".join(lines[first.lineno : end])
    else:
        body = "".join(lines[colon_line:end])
    return {
        "name": node.name,
        "qualified_name": path,
        "is_async": isinstance(node, ast.AsyncFunctionDef),
        "start_line": start,
        "end_line": end,
        "definition": "".join(lines[start - 1 : end]).rstrip("\r\n"),
        "body": body.rstrip("\r\n"),
    }


@ComponentBase.register_type(ToolBase, "GetMethodBodyTool")
class GetMethodBodyTool(ToolBase):
    """Extract a function or method body from a Python source string."""

    version: str = "0.1.0"
    name: str = "GetMethodBodyTool"
    description: str = (
        "Return the source and line range of a Python function or method."
    )
    # ToolBase types its discriminator as Literal["ToolBase"]. Each registered
    # plugin supplies its own literal for model deserialization.
    type: Literal["GetMethodBodyTool"] = "GetMethodBodyTool"  # type: ignore[assignment]
    # Deserialization validates the concrete Parameter discriminator.
    parameters: list[Parameter] = Field(  # type: ignore[assignment]
        default_factory=lambda: [
            Parameter(
                name="source",
                input_type="string",
                description="Python source text.",
                required=True,
            ),
            Parameter(
                name="method_name",
                input_type="string",
                description="A bare or dotted function name.",
                required=True,
            ),
        ]
    )

    def __call__(self, source: str, method_name: str) -> dict[str, Any]:
        """Return a definition, its body and inclusive line range, or an error.

        Args:
            source: Text of one Python module.
            method_name: Bare or dotted name. Module functions win ties.
        """
        visitor = _Definitions()
        try:
            visitor.visit(ast.parse(source))
        except (SyntaxError, ValueError, RecursionError) as exc:
            return {"error": f"Failed to parse source: {exc}"}
        matches = [
            (path, node)
            for path, node in visitor.functions
            if path == method_name
        ]
        if not matches and "." not in method_name:
            matches = [
                (path, node)
                for path, node in visitor.functions
                if node.name == method_name
            ]
        if not matches:
            return {
                "error": f"No definition of '{method_name}' found in source."
            }
        if len(matches) > 1:
            choices = ", ".join(
                f"{path} (line {node.lineno})" for path, node in matches
            )
            return {"error": f"Ambiguous method '{method_name}': {choices}"}
        return _extract(source, *matches[0])
