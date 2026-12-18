"""Audit local package metadata against actual installed provider classes."""

from importlib.metadata import distribution
from pathlib import Path
import tomllib

from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry

ROOT = Path(__file__).resolve().parents[2]


def audit():
    catalog = tomllib.loads((ROOT / "index.toml").read_text())["packages"]
    paths = [p["path"] for p in catalog]
    uv = tomllib.loads((ROOT / "pkgs/pyproject.toml").read_text())["tool"][
        "uv"
    ]
    guide = (ROOT / "docs/portable-evaluation.md").read_text()
    providers = [
        line.split("](")[1].split(")")[0].removeprefix("../")
        for line in guide.splitlines()
        if line.startswith("| [swarmauri_")
    ]
    if len(set(providers)) != 51:
        raise ValueError("Expected 51 different portable packages")
    for guide_path in providers:
        folder = Path(guide_path).parent
        name = folder.name
        if paths.count(folder.as_posix()) != 1:
            raise ValueError(f"Catalog mismatch for {name}")
        if (
            folder.relative_to("pkgs").as_posix()
            not in uv["workspace"]["members"]
        ):
            raise ValueError(f"Unknown workspace member {name}")
        if not uv["sources"][name]["workspace"]:
            raise ValueError(f"Missing workspace source for {name}")
        project = tomllib.loads(
            (ROOT / folder / "pyproject.toml").read_text()
        )["project"]
        dist = distribution(name)
        if dist.version != project["version"]:
            raise ValueError(f"Version mismatch for {name}")
        for group, entries in project["entry-points"].items():
            base = InterfaceRegistry.get_interface_for_resource(group)
            for cls, target in entries.items():
                (entry,) = dist.entry_points.select(group=group, name=cls)
                if entry.value != target or not issubclass(entry.load(), base):
                    raise ValueError(f"Entry point mismatch for {cls}")
                key = f"{group}.{cls}"
                registry = PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY
                if registry[key] != f"{name}.{cls}":
                    raise ValueError(f"Facade mismatch for {cls}")
    return len(providers)


if __name__ == "__main__":
    print(f"Verified {audit()} installed providers")
