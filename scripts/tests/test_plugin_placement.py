"""Keep the marketplace bundle and its SDK components in their own layers."""

import json
import tomllib
from pathlib import Path


ROOT = Path(__file__).resolve().parents[2]


def test_codex_plugin_locations():
    marketplace = ROOT / ".agents/plugins/marketplace.json"
    plugins = json.loads(marketplace.read_bytes())["plugins"]
    paths = {item["name"]: item["source"]["path"] for item in plugins}
    assert len(paths) == len(plugins)
    assert paths["image-provenance"] == (
        "./pkgs/60-plugins/swarmauri_plugin_image_provenance"
    )
    for name, source in paths.items():
        path = (ROOT / source).resolve()
        if name == "swarmauri-sdk-authoring":
            assert path == ROOT / "plugins/swarmauri-sdk-authoring"
        else:
            assert path.is_relative_to(ROOT / "pkgs/60-plugins")
        manifest = path / ".codex-plugin/plugin.json"
        assert json.loads(manifest.read_bytes())["name"] == name


def test_image_tools_follow_signing_providers():
    with (ROOT / "index.toml").open("rb") as stream:
        entries = {row["id"]: row for row in tomllib.load(stream)["packages"]}
    previous = -1
    for package in (
        "swarmauri-signing-pdf",
        "mediasigner",
        "swarmauri-tool-signimage",
        "swarmauri-tool-verifyimage",
    ):
        row = entries[package]
        assert row["layer"] == "40-standards"
        assert row["order"] > previous
        previous = row["order"]
        path = ROOT / row["path"] / "pyproject.toml"
        with path.open("rb") as stream:
            metadata = tomllib.load(stream)["tool"]["readme_standards"]
        assert metadata["package_path"] == row["path"]
        assert metadata["layer"] == "standards"
