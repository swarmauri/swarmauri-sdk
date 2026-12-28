"""Build a declaration index from Python source snapshots."""

import ast
from collections.abc import Iterator
from typing import Any, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_parameter_default.Parameter import Parameter

_MAX_MODULES = 100
_MAX_BYTES = 2 * 1024 * 1024
_MAX_ENTRIES = 10_000
_MAX_NAME = 1024


def _names(target: ast.expr) -> Iterator[str]:
    """Unpack assignment targets without treating receivers as bindings."""
    if isinstance(target, ast.Name):
        yield target.id
    elif isinstance(target, ast.Starred):
        yield from _names(target.value)
    elif isinstance(target, (ast.Tuple, ast.List)):
        for item in target.elts:
            yield from _names(item)


def _declarations(
    tree: ast.Module, include_locals: bool
) -> Iterator[tuple[str, str, ast.stmt]]:
    """Track lexical parents through branches, handlers and match cases."""
    stack: list[tuple[ast.AST, str, str]] = [(tree, "", "module")]
    while stack:
        node, prefix, scope = stack.pop()
        if isinstance(
            node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            path = prefix + node.name
            if isinstance(node, ast.ClassDef):
                kind = "class"
            else:
                kind = "method" if scope == "class" else "function"
            yield path, kind, node
            scope = kind
            prefix = path + "."
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            if include_locals or scope in ("module", "class"):
                targets = (
                    node.targets
                    if isinstance(node, ast.Assign)
                    else [node.target]
                )
                kind = "attribute" if scope == "class" else "variable"
                for target in targets:
                    for name in _names(target):
                        yield prefix + name, kind, node
            continue
        for child in reversed(list(ast.iter_child_nodes(node))):
            if isinstance(
                child, (ast.stmt, ast.ExceptHandler, ast.match_case)
            ):
                stack.append((child, prefix, scope))


@ComponentBase.register_type(ToolBase, "CreateIndexTool")
class CreateIndexTool(ToolBase):
    """Index each declared path without executing user code."""

    version: str = "0.1.0"
    name: str = "CreateIndexTool"
    description: str = "Index Python declarations by qualified name."
    # Preserve the registered subtype and concrete parameter discriminator
    # when restoring JSON through the narrower ToolBase field definitions.
    type: Literal["CreateIndexTool"] = "CreateIndexTool"  # type: ignore[assignment]
    parameters: list[Parameter] = Field(  # type: ignore[assignment]
        default_factory=lambda: [
            Parameter(
                name="sources",
                input_type="object",
                description="File labels mapped to Python source.",
                required=True,
            ),
            Parameter(
                name="include_locals",
                input_type="boolean",
                description="Include local assignments (default true).",
                required=False,
            ),
        ]
    )

    def __call__(
        self, sources: dict[str, str], include_locals: bool = True
    ) -> dict[str, Any]:
        """Return the index and any per-module parse errors.

        Args:
            sources: Python text keyed by a caller-supplied file label.
            include_locals: Whether to include assignments in functions.
        """
        if not isinstance(sources, dict) or len(sources) > _MAX_MODULES:
            return {"error": "Supply a mapping of up to 100 modules."}
        if not isinstance(include_locals, bool):
            return {"error": "include_locals must be a boolean."}
        size = 0
        for label, source in sources.items():
            if (
                not isinstance(label, str)
                or len(label) > 512
                or not label.strip()
                or not isinstance(source, str)
            ):
                return {"error": "Use a file label (1–512 chars) and text."}
            try:
                size += len(label.encode()) + len(source.encode())
            except UnicodeEncodeError:
                return {"error": "Supply valid UTF-8 text."}
            if size > _MAX_BYTES:
                return {"error": "The input exceeds 2 MiB."}

        index: dict[str, list[dict[str, Any]]] = {}
        errors: dict[str, str] = {}
        count = 0
        try:
            for label, source in sources.items():
                try:
                    tree = ast.parse(source)
                except (SyntaxError, ValueError, RecursionError) as exc:
                    errors[label] = str(exc)
                    continue
                for path, kind, node in _declarations(tree, include_locals):
                    count += 1
                    if count > _MAX_ENTRIES or len(path) > _MAX_NAME:
                        return {"error": "Too many entries or name too long."}
                    site: dict[str, Any] = {
                        "file": label,
                        "kind": kind,
                        "line": node.lineno,
                        "end_line": node.end_lineno,
                    }
                    if isinstance(
                        node, (ast.FunctionDef, ast.AsyncFunctionDef)
                    ):
                        site["async"] = isinstance(node, ast.AsyncFunctionDef)
                    index.setdefault(path, []).append(site)
        except RecursionError:
            # Fail the whole request: no partial index or source text.
            return {"error": "Declaration nesting is too deep to index."}
        return {"index": index, "errors": errors}
