"""Opt-in pytest checks for SDK packages that consume wire shapes."""

import ast
from pathlib import Path

import pytest


def _check_ownership(root: Path) -> None:
    files = list(root.rglob("*.py"))
    assert files, f"No Python sources found in {root}"
    misplaced = []
    for path in files:
        tree = ast.parse(path.read_bytes(), filename=str(path))
        aliases = {"TypedDict"}
        for node in ast.walk(tree):
            if isinstance(node, ast.ImportFrom) and node.module in {
                "typing",
                "typing_extensions",
            }:
                aliases.update(
                    item.asname or item.name
                    for item in node.names
                    if item.name == "TypedDict"
                )
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef) and any(
                ast.unparse(parent).split(".")[-1] in aliases
                for parent in node.bases
            ):
                misplaced.append(
                    f"{path.relative_to(root)}:{node.lineno} {node.name}"
                )
    assert not misplaced, (
        f"Declare wire shapes in swarmauri_specs: {misplaced}"
    )


@pytest.fixture
def assert_specs_ownership():
    """Check the installed consumer, including its nested modules."""

    def check(package):
        _check_ownership(Path(package.__file__).resolve().parent)

    return check
