"""Check the release contract without importing optional dependencies."""

from pathlib import Path
import tomllib
import ast
import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.unit
@pytest.mark.parametrize(
    "package,relative",
    [
        ("pkgs/70-experimental/monotone_ops", "src/monotone_ops/__init__.py"),
        ("pkgs/70-experimental/mto", "src/mto/__init__.py"),
        ("pkgs/10-interfaces/swarmauri_core", "swarmauri_core/__init__.py"),
        (
            "pkgs/40-standards/swarmauri_workflow_documentassistant",
            "swarmauri_workflow_documentassistant/__init__.py",
        ),
        ("pkgs/70-experimental/layout_engine", "src/layout_engine/__init__.py"),
        (
            "pkgs/50-community/swarmauri_tool_dalechallreadability",
            "swarmauri_tool_dalechallreadability/__init__.py",
        ),
    ],
)
def test_module_release_versions(package, relative):
    directory = ROOT / package
    project = tomllib.loads((directory / "pyproject.toml").read_text(encoding="utf-8"))[
        "project"
    ]
    source = ast.parse((directory / relative).read_bytes())
    values = [
        ast.literal_eval(node.value)
        for node in source.body
        if isinstance(node, ast.Assign)
        and any(isinstance(t, ast.Name) and t.id == "__version__" for t in node.targets)
    ]
    assert values == [project["version"]]
