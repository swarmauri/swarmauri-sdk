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
    assert entries["embedxmp"]["layer"] == "60-plugins"
    previous = ("", -1)
    for package, layer in (
        ("swarmauri-signing-pdf", "40-standards"),
        ("mediasigner", "40-standards"),
        ("swarmauri-tool-signimage", "50-community"),
        ("swarmauri-tool-verifyimage", "50-community"),
    ):
        row = entries[package]
        assert row["layer"] == layer
        assert (layer, row["order"]) > previous
        previous = (layer, row["order"])
        path = ROOT / row["path"] / "pyproject.toml"
        with path.open("rb") as stream:
            metadata = tomllib.load(stream)["tool"]["readme_standards"]
        assert metadata["package_path"] == row["path"]
        assert metadata["layer"] == layer.split("-", 1)[1]


def test_component_layers_and_workspace_membership():
    with (ROOT / "index.toml").open("rb") as stream:
        entries = {row["id"]: row for row in tomllib.load(stream)["packages"]}
    with (ROOT / "pkgs/pyproject.toml").open("rb") as stream:
        members = tomllib.load(stream)["tool"]["uv"]["workspace"]["members"]

    for name in (
        "tool_inspectcontent",
        "tool_signcontent",
        "tool_verifycontent",
        "tool_generateimage",
        "toolkit_review",
        "toolkit_image",
        "agent_image_tool",
        "agent_image_skill",
    ):
        layer = "40-standards" if name.endswith("content") else "50-community"
        package = f"swarmauri_{name}"
        row = entries[package.replace("_", "-")]
        assert row["layer"] == layer
        member = f"{layer}/{package}"
        assert row["path"] == f"pkgs/{member}"
        assert [m for m in members if m.endswith(f"/{package}")] == [member]
        with (ROOT / row["path"] / "pyproject.toml").open("rb") as stream:
            metadata = tomllib.load(stream)["tool"]["readme_standards"]
        assert metadata["package_path"] == row["path"]
        assert metadata["layer"] == layer.split("-", 1)[1]

    toolkit = entries["swarmauri-toolkit-image"]["order"]
    for tool in ("generateimage", "signimage"):
        assert entries[f"swarmauri-tool-{tool}"]["order"] < toolkit
    assert (
        toolkit
        < entries["swarmauri-agent-image-tool"]["order"]
        < entries["swarmauri-agent-image-skill"]["order"]
    )


def test_community_integrations_and_schema_exception():
    with (ROOT / "index.toml").open("rb") as stream:
        entries = {row["id"]: row for row in tomllib.load(stream)["packages"]}
    with (ROOT / "pkgs/pyproject.toml").open("rb") as stream:
        members = tomllib.load(stream)["tool"]["uv"]["workspace"]["members"]
    for name, layer in (
        ("agent-missingness", "50-community"),
        ("agent-wimse", "50-community"),
        ("tool-matplotlib", "50-community"),
        ("agent-runner", "40-standards"),
        ("agent-package-maintenance", "40-standards"),
        ("tool-askuser", "40-standards"),
    ):
        row = entries[f"swarmauri-{name}"]
        package = "swarmauri_" + name.replace("-", "_")
        assert row["layer"] == layer
        assert row["path"] == f"pkgs/{layer}/{package}"
        assert f"{layer}/{package}" in members
        with (ROOT / row["path"] / "pyproject.toml").open("rb") as stream:
            metadata = tomllib.load(stream)["tool"]["readme_standards"]
        assert metadata["layer"] == layer.split("-", 1)[1]

    with (ROOT / "pkgs/80-facades/swarmauri/pyproject.toml").open(
        "rb"
    ) as stream:
        extras = tomllib.load(stream)["project"]["optional-dependencies"]
    assert "swarmauri_tool_matplotlib" not in extras["default"]
    assert "swarmauri_tool_matplotlib" in extras["full"]
