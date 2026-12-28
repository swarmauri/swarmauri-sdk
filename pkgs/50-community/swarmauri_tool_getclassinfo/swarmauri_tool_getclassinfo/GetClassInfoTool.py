"""Describe class declarations in a single Python source file."""

import ast
from typing import Any, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_parameter_default.Parameter import Parameter


_MAX_BYTES = 2 * 1024 * 1024
_MAX_REFERENCES = 10_000


class _ClassIndex(ast.NodeVisitor):
    """Index class paths without importing bases or evaluating decorators."""

    def __init__(self) -> None:
        self.path: list[str] = []
        self.classes: dict[str, list[ast.ClassDef]] = {}

    def _scope(
        self, node: ast.ClassDef | ast.FunctionDef | ast.AsyncFunctionDef
    ) -> None:
        self.path.append(node.name)
        if isinstance(node, ast.ClassDef):
            self.classes.setdefault(".".join(self.path), []).append(node)
        self.generic_visit(node)
        self.path.pop()

    visit_ClassDef = visit_FunctionDef = visit_AsyncFunctionDef = _scope


class _Members(ast.NodeVisitor):
    """Collect declarations in the class suite, stopping at child scopes."""

    def __init__(self) -> None:
        self.attributes: list[dict[str, Any]] = []
        self.methods: list[dict[str, Any]] = []
        self.nested: list[str] = []

    def _attribute(
        self, node: ast.expr, annotation: ast.expr | None = None
    ) -> None:
        if isinstance(node, ast.Name):
            self.attributes.append(
                {
                    "name": node.id,
                    "line": node.lineno,
                    "annotation": ast.unparse(annotation)
                    if annotation
                    else None,
                }
            )
        elif isinstance(node, (ast.Tuple, ast.List)):
            for item in node.elts:
                self._attribute(item)
        elif isinstance(node, ast.Starred):
            self._attribute(node.value)

    def visit_AnnAssign(self, node: ast.AnnAssign) -> None:
        """Include annotations without a default value."""
        self._attribute(node.target, node.annotation)

    def visit_Assign(self, node: ast.Assign) -> None:
        """Record each bound name once per assignment."""
        for target in node.targets:
            self._attribute(target)

    def visit_ClassDef(self, node: ast.ClassDef) -> None:
        """Keep the name, leaving the inner members to their own lookup."""
        self.nested.append(node.name)

    def _method(self, node: ast.FunctionDef | ast.AsyncFunctionDef) -> None:
        self.methods.append(
            {
                "name": node.name,
                "line": node.lineno,
                "is_async": isinstance(node, ast.AsyncFunctionDef),
                "parameters": ast.unparse(node.args),
                "returns": ast.unparse(node.returns) if node.returns else None,
                "decorators": [ast.unparse(d) for d in node.decorator_list],
            }
        )

    visit_FunctionDef = visit_AsyncFunctionDef = _method


def _references(tree: ast.Module, name: str) -> list[dict[str, Any]] | None:
    """Return possible reads in source order, or None on overflow."""
    nodes: list[ast.Name | ast.Attribute] = []
    for n in ast.walk(tree):
        if not isinstance(n, (ast.Name, ast.Attribute)):
            continue
        if not isinstance(n.ctx, ast.Load):
            continue
        if (n.id if isinstance(n, ast.Name) else n.attr) != name:
            continue
        if len(nodes) >= _MAX_REFERENCES:
            return None
        nodes.append(n)
    nodes.sort(key=lambda n: (n.lineno, n.col_offset))
    return [{"line": n.lineno, "expression": ast.unparse(n)} for n in nodes]


def _describe(
    tree: ast.Module, path: str, node: ast.ClassDef
) -> dict[str, Any]:
    references = _references(tree, node.name)
    if references is None:
        return {"error": "Too many reference candidates."}
    members = _Members()
    for statement in node.body:
        members.visit(statement)
    return {
        "name": node.name,
        "qualified_name": path,
        "line": node.lineno,
        "docstring": ast.get_docstring(node),
        "bases": [ast.unparse(base) for base in node.bases],
        "keywords": [ast.unparse(kw) for kw in node.keywords],
        "decorators": [ast.unparse(d) for d in node.decorator_list],
        "attributes": members.attributes,
        "methods": members.methods,
        "nested_classes": members.nested,
        "references": references,
    }


@ComponentBase.register_type(ToolBase, "GetClassInfoTool")
class GetClassInfoTool(ToolBase):
    """Inspect a class and locate candidate references in its module."""

    version: str = "0.1.0"
    name: str = "GetClassInfoTool"
    description: str = (
        "Describe a Python class, its members and name references."
    )
    # ToolBase declares Literal["ToolBase"]. Registered plugins need their
    # own literal for the serialized type discriminator.
    type: Literal["GetClassInfoTool"] = "GetClassInfoTool"  # type: ignore[assignment]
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
                name="class_name",
                input_type="string",
                description="A bare or dotted class name.",
                required=True,
            ),
        ]
    )

    def __call__(self, source: str, class_name: str) -> dict[str, Any]:
        """Return class metadata or an error for an invalid lookup.

        The source must fit in 2 MiB of UTF-8. More than 10,000 candidate
        references also returns an error without partial results.

        Args:
            source: Text of one Python module.
            class_name: Bare or dotted name. Module classes win ties.
        """
        if not isinstance(source, str):
            return {"error": "Supply valid UTF-8 source text."}
        if len(source) > _MAX_BYTES:
            return {"error": "Source exceeds 2 MiB."}
        try:
            size = len(source.encode("utf-8"))
        except UnicodeEncodeError:
            return {"error": "Supply valid UTF-8 source text."}
        if size > _MAX_BYTES:
            return {"error": "Source exceeds 2 MiB."}
        try:
            tree = ast.parse(source)
            index = _ClassIndex()
            index.visit(tree)
            matches = [
                (path, node)
                for path, entries in index.classes.items()
                if path == class_name
                or (
                    "." not in class_name
                    and class_name not in index.classes
                    and path.rsplit(".", 1)[-1] == class_name
                )
                for node in entries
            ]
            if not matches:
                return {"error": f"No class named '{class_name}' found."}
            if len(matches) > 1:
                candidates = ", ".join(
                    f"{path} (line {n.lineno})" for path, n in matches
                )
                return {
                    "error": f"Ambiguous class '{class_name}': {candidates}"
                }
            return _describe(tree, *matches[0])
        except (SyntaxError, ValueError, RecursionError) as exc:
            return {"error": f"Failed to inspect source: {exc}"}
