"""Validate index.toml against its contract and the checkout."""

import os
import tomllib
from pathlib import Path

from index_toml_contracts import load


ROOT = Path(__file__).resolve().parents[2]
IGNORED_DIRECTORIES = {
    ".benchmarks",
    ".mypy_cache",
    ".pytest_cache",
    ".ruff_cache",
    ".tmp",
    ".uv-cache",
    ".venv",
    "__pycache__",
}


def test_index_toml_contract():
    load(ROOT / "index.toml")


def test_index_toml_covers_package_directories():
    with (ROOT / "index.toml").open("rb") as stream:
        indexed = {entry["path"] for entry in tomllib.load(stream)["packages"]}

    package_root = ROOT / "pkgs"
    discovered = set()
    for directory, children, files in os.walk(package_root):
        children[:] = [child for child in children if child not in IGNORED_DIRECTORIES]
        path = Path(directory)
        if path != package_root and "pyproject.toml" in files:
            discovered.add(path.relative_to(ROOT).as_posix())

    missing = sorted(discovered - indexed)
    stale = sorted(indexed - discovered)
    assert not missing and not stale, (
        f"Missing from index.toml: {missing}\n"
        f"Listed in index.toml without a package directory: {stale}"
    )
