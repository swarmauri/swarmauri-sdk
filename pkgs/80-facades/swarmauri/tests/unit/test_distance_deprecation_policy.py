import re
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

DISTANCE_WORKSPACE_PACKAGES = [
    package_name
    for package_name in DISTANCE_PACKAGES
    if package_name != "swamauri_metric_wasserstein"
]


def _member(package_name: str) -> str:
    if package_name.startswith("swarmauri_distance_"):
        return f"997_deprecated_pending_migration/{package_name}"
    return f"40-standards/{package_name}"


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
        if package_name in DISTANCE_WORKSPACE_PACKAGES:
            assert "swarmauri_base>=0.11.3,<0.12" in text
            assert "swarmauri_standard" not in text
            assert "swarmauri.distances" not in text
        else:
            assert ">=0.11.0.dev5,<0.12" in text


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
def test_wasserstein_metric_uses_metric_entry_point_namespace():
    root = _repo_root()
    pyproject = (
        root
        / "pkgs"
        / "40-standards"
        / "swamauri_metric_wasserstein"
        / "pyproject.toml"
    ).read_text(encoding="utf-8")

    assert "[project.entry-points.'swarmauri.metrics']" in pyproject
    assert "[project.entry-points.'swarmauri.distances']" not in pyproject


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
