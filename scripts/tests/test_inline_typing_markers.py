"""Check the release contract without importing optional dependencies."""

from pathlib import Path
import tomllib
import pytest

ROOT = Path(__file__).resolve().parents[2]


@pytest.mark.unit
@pytest.mark.parametrize(
    "package,relative",
    [
        ("pkgs/00-typing/swarmauri_typing", "swarmauri_typing/py.typed"),
        (
            "pkgs/40-standards/swarmauri_middleware_cachecontrol",
            "swarmauri_middleware_cachecontrol/py.typed",
        ),
        ("pkgs/40-standards/swarmauri_pop_cwt", "swarmauri_pop_cwt/py.typed"),
        ("pkgs/40-standards/swarmauri_pop_dpop", "swarmauri_pop_dpop/py.typed"),
        ("pkgs/40-standards/swarmauri_pop_x509", "swarmauri_pop_x509/py.typed"),
    ],
)
def test_inline_typing_markers(package, relative):
    directory = ROOT / package
    project = tomllib.loads((directory / "pyproject.toml").read_text(encoding="utf-8"))[
        "project"
    ]
    assert "Typing :: Typed" in project["classifiers"]
    assert (directory / relative).is_file()
