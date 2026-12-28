"""Validate index.toml against its contract and the checkout."""

import os
import tomllib
from index_toml_contracts.layout import resolve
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


def test_deprecation_layers_and_dependencies():
    catalog = resolve(tomllib.loads((ROOT / "index.toml").read_text(encoding="utf-8")), ROOT)
    workspace = tomllib.loads(
        (ROOT / "pkgs/pyproject.toml").read_text(encoding="utf-8")
    )
    uv = workspace["tool"]["uv"]
    pending = "997_deprecated_pending_migration"
    retired = {"990_deprecated_unpublished", pending, "999_deprecated_dead"}
    layers = {layer["id"]: layer["order"] for layer in catalog["layers"]}
    assert "90-deprecated" not in layers
    for layer in retired:
        assert layers[layer] == int(layer[:3])

    packages = catalog["packages"]
    deprecated = {p["id"] for p in packages if p["layer"] in retired}
    for package in packages:
        layer = package["layer"]
        if layer not in retired:
            assert not deprecated.intersection(package.get("dependencies", [])), (
                package["id"]
            )
            continue
        member = Path(package["path"]).relative_to("pkgs")
        assert member.parts[0] == layer
        metadata = package["metadata"]["swarmauri"]
        assert metadata["maturity"] == "deprecated"
        assert metadata["workspace"] == (layer == pending)
        assert (member.as_posix() in uv["workspace"]["members"]) == (layer == pending)
        assert (package["name"] in uv["sources"]) == (layer == pending)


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


def test_demo_layer_and_standalone_project():
    index = tomllib.loads((ROOT / "index.toml").read_text(encoding="utf-8"))
    catalog = resolve(index, ROOT)
    layers = {layer["id"]: layer["order"] for layer in catalog["layers"]}
    assert layers["60-plugins"] < layers["80-facades"] < layers["90-demos"]
    assert layers["90-demos"] < layers["95-tests"]

    demos = [p for p in index["packages"] if p["layer"] == "90-demos"]
    assert any(p["id"] == "swarmauri-demo-delegated-https-agents" for p in demos)
    lower = {
        p["path"]
        for p in index["packages"]
        if layers[p["layer"]] < layers["90-demos"]
    }
    for demo in demos:
        directory = ROOT / demo["path"]
        assert demo["metadata"]["swarmauri"]["workspace"] is False
        assert (directory / "uv.lock").is_file()
        manifest = tomllib.loads(
            (directory / "pyproject.toml").read_text(encoding="utf-8")
        )
        assert manifest["project"]["name"] == demo["id"]
        assert manifest["project"]["scripts"]
        for source in manifest["tool"]["uv"]["sources"].values():
            target = (directory / source["path"]).resolve()
            assert target.relative_to(ROOT).as_posix() in lower
