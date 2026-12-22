"""Locate definitions and reads in supplied Python source snapshots."""

import ast
import heapq
import keyword
from collections.abc import Iterator
from typing import Any, Literal

from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools.ToolBase import ToolBase
from swarmauri_standard.tools.Parameter import Parameter

_MAX_FILES = 100
_MAX_BYTES = 2 * 1024 * 1024
_MAX_HITS = 100
_MAX_SNIPPETS = 256 * 1024
_Hit = tuple[int, int, str, str]


def _matches(node: ast.expr, parts: list[str]) -> bool:
    """Match a bare leaf or the complete attribute chain."""
    if len(parts) == 1:
        return (
            isinstance(node, ast.Name)
            and node.id == parts[0]
            or isinstance(node, ast.Attribute)
            and node.attr == parts[0]
        )
    for part in reversed(parts[1:]):
        if not isinstance(node, ast.Attribute) or node.attr != part:
            return False
        node = node.value
    return isinstance(node, ast.Name) and node.id == parts[0]


def _hits(tree: ast.Module, parts: list[str]) -> Iterator[_Hit]:
    """Carry the parent expression and lexical scope down the syntax tree."""
    stack: list[tuple[ast.AST, ast.AST | None, str]] = [(tree, None, "")]
    query = ".".join(parts)
    while stack:
        node, parent, scope = stack.pop()
        if isinstance(
            node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
        ):
            path = f"{scope}.{node.name}" if scope else node.name
            if query in (node.name, path):
                yield node.lineno, node.col_offset, scope, "definition"
            # Decorators, bases and defaults are evaluated outside the body.
            for child in ast.iter_child_nodes(node):
                stack.append(
                    (
                        child,
                        node,
                        path if isinstance(child, ast.stmt) else scope,
                    )
                )
            continue
        if (
            isinstance(node, (ast.Name, ast.Attribute))
            and isinstance(node.ctx, ast.Load)
            and _matches(node, parts)
        ):
            called = isinstance(parent, ast.Call) and parent.func is node
            # An attribute may appear on a later line than its receiver.
            yield (
                node.end_lineno or node.lineno,
                node.end_col_offset or node.col_offset,
                scope,
                "call" if called else "reference",
            )
        for child in ast.iter_child_nodes(node):
            stack.append((child, node, scope))


@ComponentBase.register_type(ToolBase, "GetRelevantCodeTool")
class GetRelevantCodeTool(ToolBase):
    """Find uses of a Python symbol with nearby lines and enclosing scope."""

    version: str = "0.1.0"
    name: str = "GetRelevantCodeTool"
    description: str = "Find Python definitions, calls and reads with context."
    # ToolBase declares its own literal and base parameters. Restore the
    # concrete discriminators when deserializing this registered tool.
    type: Literal["GetRelevantCodeTool"] = "GetRelevantCodeTool"  # type: ignore[assignment]
    parameters: list[Parameter] = Field(  # type: ignore[assignment]
        default_factory=lambda: [
            Parameter(
                name="sources",
                input_type="object",
                description="File labels mapped to Python text.",
                required=True,
            ),
            Parameter(
                name="query",
                input_type="string",
                description="Bare identifier or exact dotted path.",
                required=True,
            ),
            Parameter(
                name="context_lines",
                input_type="integer",
                description="Lines on either side (0 to 8).",
                required=False,
            ),
        ]
    )

    def __call__(
        self, sources: dict[str, str], query: str, context_lines: int = 2
    ) -> dict[str, Any]:
        """Return ordered occurrences, per-file syntax errors and truncation.

        Args:
            sources: File labels and their Python source, in search order.
            query: Bare identifier or exact dotted name.
            context_lines: Number of lines before and after each hit.
        """
        if not isinstance(sources, dict) or len(sources) > _MAX_FILES:
            return {"error": "Supply a mapping of up to 100 files."}
        if type(context_lines) is not int or not 0 <= context_lines <= 8:
            return {"error": "context_lines must be an integer from 0 to 8."}
        parts = query.split(".") if isinstance(query, str) else []
        if not parts or any(
            not p.isidentifier() or keyword.iskeyword(p) for p in parts
        ):
            return {"error": "Use a Python identifier or dotted name."}
        size = 0
        for label, source in sources.items():
            if (
                not isinstance(label, str)
                or not label.strip()
                or not isinstance(source, str)
            ):
                return {
                    "error": "Use nonempty file labels and source strings."
                }
            try:
                size += len(label.encode()) + len(source.encode())
            except UnicodeEncodeError:
                return {"error": "Supply valid UTF-8 text."}
            if size > _MAX_BYTES:
                return {"error": "The input exceeds 2 MiB."}

        matches: list[dict[str, Any]] = []
        errors: dict[str, str] = {}
        remaining = _MAX_SNIPPETS
        for label, source in sources.items():
            try:
                tree = ast.parse(source)
            except (SyntaxError, ValueError, RecursionError) as exc:
                errors[label] = str(exc)
                continue
            # AST field order can differ from source order. Keep only the
            # next page plus one hit to distinguish exact and partial results.
            hits = heapq.nsmallest(
                _MAX_HITS + 1 - len(matches), _hits(tree, parts)
            )
            lines = (
                source.replace("\r\n", "\n").replace("\r", "\n").split("\n")
            )
            if lines and not lines[-1]:
                lines.pop()
            for line, _, scope, kind in hits:
                start = max(1, line - context_lines)
                end = min(len(lines), line + context_lines)
                snippet = "\n".join(lines[start - 1 : end])
                remaining -= len(snippet.encode())
                if len(matches) == _MAX_HITS or remaining < 0:
                    return {
                        "matches": matches,
                        "errors": errors,
                        "truncated": True,
                    }
                matches.append(
                    {
                        "file": label,
                        "scope": scope,
                        "kind": kind,
                        "line": line,
                        "start_line": start,
                        "end_line": end,
                        "snippet": snippet,
                    }
                )
        return {"matches": matches, "errors": errors, "truncated": False}
