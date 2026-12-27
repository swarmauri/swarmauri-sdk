"""Retain coverage for migrated packages outside the active README inventory."""

from pathlib import Path
import tomllib

import pytest
from readme_standards.check import check_package

ROOT = Path(__file__).resolve().parents[2]


def migrated_exclusions():
    with (ROOT / "pyproject.toml").open("rb") as stream:
        exclusions = tomllib.load(stream)["tool"]["readme_standards"]["exclude"]
    packages = set()
    for pattern in exclusions:
        for folder in ROOT.glob(pattern):
            if not folder.is_relative_to(ROOT / "pkgs"):
                continue
            for manifest in folder.rglob("pyproject.toml"):
                readme = manifest.with_name("README.md")
                if readme.is_file() and (
                    "<!-- readme-standards:begin branding -->"
                    in readme.read_text(encoding="utf-8", errors="ignore")
                ):
                    packages.add(manifest.parent)
    return sorted(packages)


@pytest.mark.unit
@pytest.mark.parametrize(
    "package", migrated_exclusions(), ids=lambda p: p.relative_to(ROOT).as_posix()
)
def test_migrated_readme_outside_active_inventory(package):
    issues = check_package(package)
    assert not issues, "\n".join(map(str, issues))
