"""Run inside a checkout with all listed entry points installed."""

from pathlib import Path
import csv
from importlib.metadata import distribution, entry_points
from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry


def verify():
    with Path(__file__).with_name("packages.csv").open(encoding="utf8") as f:
        rows = list(csv.DictReader(f))
    installed = entry_points()
    seen = set()
    for row in rows:
        group, name = row["group"], row["component"]
        dist = distribution(row["distribution"])
        (entry,) = dist.entry_points.select(group=group, name=name)
        if (group, name) in seen or len(installed.select(group=group, name=name)) != 1:
            raise ValueError(f"Duplicate entry {group}.{name}")
        seen.add((group, name))
        cls = entry.load()
        base = InterfaceRegistry.get_interface_for_resource(group)
        target = PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[group + "." + name]
        if target != entry.value.replace(":", ".") or not issubclass(cls, base):
            raise ValueError(row)
    print(len(rows), "registrations verified")


if __name__ == "__main__":
    verify()
