import re
import tomllib
from pathlib import Path

import pytest

DISTANCE_PACKAGES = [
    "swarmauri_distance_canberra",
    "swarmauri_distance_chebyshev",
    "swarmauri_distance_chi_squared",
    "swarmauri_distance_cosine",
    "swarmauri_distance_euclidean",
    "swarmauri_distance_haversine",
    "swarmauri_distance_jaccard_index",
    "swarmauri_distance_levenshtein",
    "swarmauri_distance_manhattan",
    "swarmauri_distance_minkowski",
    "swarmauri_distance_sorensen_dice",
    "swarmauri_distance_squared_euclidean",
    "swamauri_metric_wasserstein",
]

DISTANCE_WORKSPACE_PACKAGES = DISTANCE_PACKAGES


def _member(package_name: str) -> str:
    return f"997_deprecated_pending_migration/{package_name}"


def _repo_root() -> Path:
    return Path(__file__).resolve().parents[5]


def _extract_version_tuple(pyproject_text: str) -> tuple[int, int, int]:
    match = re.search(
        r'^version = "(\d+)\.(\d+)\.(\d+)', pyproject_text, re.MULTILINE
    )
    if not match:
        raise AssertionError(
            "Unable to determine Swarmauri version from pyproject.toml"
        )
    return tuple(int(group) for group in match.groups())


@pytest.mark.unit
def test_distance_packages_are_marked_inactive_and_capped_to_current_release():
    root = _repo_root()
    for package_name in DISTANCE_PACKAGES:
        pyproject = root / "pkgs" / _member(package_name) / "pyproject.toml"
        text = pyproject.read_text(encoding="utf-8")
        assert "Development Status :: 7 - Inactive" in text
        assert "swarmauri_base>=0.11.3,<0.12" in text
        assert "swarmauri_standard" not in text
        assert "swarmauri.distances" not in text


@pytest.mark.unit
def test_distance_package_readmes_include_replacement_guidance():
    root = _repo_root()
    for package_name in DISTANCE_PACKAGES:
        package_dir = root / "pkgs" / _member(package_name)
        readme = (package_dir / "README.md").read_text(encoding="utf-8")

        assert "Preferred package:" in readme
        if package_name == "swarmauri_distance_cosine":
            assert (
                "https://pypi.org/project/swarmauri_similarity_cosine/"
                in readme
            )
            assert "1.0 - similarity" in readme
            continue
        if package_name in DISTANCE_WORKSPACE_PACKAGES:
            assert "Preferred package: [swarmauri_standard]" not in readme
            assert "Preferred package: [swarmauri_" in readme


@pytest.mark.unit
def test_distance_workspace_members_have_root_sources():
    root = _repo_root()
    root_pyproject = (root / "pkgs" / "pyproject.toml").read_text(
        encoding="utf-8"
    )

    for package_name in DISTANCE_WORKSPACE_PACKAGES:
        assert f'"{_member(package_name)}"' in root_pyproject
        assert f"{package_name} = {{ workspace = true }}" in root_pyproject


@pytest.mark.unit
def test_wasserstein_plugin_owners():
    pkgs = _repo_root() / "pkgs"
    legacy = pkgs / _member("swamauri_metric_wasserstein")
    assert not tomllib.loads((legacy / "pyproject.toml").read_text("utf8"))[
        "project"
    ].get("entry-points")
    for family, cls in (
        ("metric", "WassersteinMetric"),
        ("pseudometric", "WassersteinPseudometric"),
    ):
        name = f"swarmauri_{family}_wasserstein"
        manifest = pkgs / "40-standards" / name / "pyproject.toml"
        assert tomllib.loads(manifest.read_text("utf8"))["project"][
            "entry-points"
        ] == {f"swarmauri.{family}s": {cls: f"{name}:{cls}"}}


@pytest.mark.unit
def test_distance_packages_removed_by_v0120():
    root = _repo_root()
    swarmauri_pyproject = (
        root / "pkgs" / "80-facades" / "swarmauri" / "pyproject.toml"
    ).read_text(encoding="utf-8")
    version_tuple = _extract_version_tuple(swarmauri_pyproject)
    if version_tuple < (0, 12, 0):
        pytest.skip(
            "Distance compatibility aliases remain supported before v0.12.0"
        )

    workspace = (root / "pkgs" / "pyproject.toml").read_text(encoding="utf-8")
    interface_registry = (
        root
        / "pkgs"
        / "80-facades"
        / "swarmauri"
        / "swarmauri"
        / "interface_registry.py"
    ).read_text(encoding="utf-8")
    plugin_registry = (
        root
        / "pkgs"
        / "80-facades"
        / "swarmauri"
        / "swarmauri"
        / "plugin_citizenship_registry.py"
    ).read_text(encoding="utf-8")

    assert "swarmauri.distances" not in interface_registry
    assert "swarmauri.distances." not in plugin_registry
    for package_name in DISTANCE_PACKAGES:
        assert _member(package_name) not in workspace
        assert not (root / "pkgs" / _member(package_name)).exists()
        assert (root / "pkgs" / "999_deprecated_dead" / package_name).exists()
