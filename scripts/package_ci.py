"""Build the two package test matrices for changed files."""

import json
import os
from pathlib import Path
import tomllib

from scripts.package_evidence import filter_matrix
from scripts.pypi_environment import ARCHIVED


def select_packages(packages, changes: bytes):
    package_roots = {
        Path(entry["path"]) for entry in packages if entry["layer"] not in ARCHIVED
    }
    selected = set()
    for file in changes.split(b"\0"):
        if not file:
            continue
        path = Path(os.fsdecode(file))
        if path.suffix in {".md", ".rst"}:
            continue
        for parent in path.parents:
            if parent in package_roots:
                selected.add(parent.relative_to("pkgs").as_posix())
                break

    if len(selected) > 512:
        raise SystemExit(
            f"Detected {len(selected)} packages, exceeding the two 256-job matrices."
        )

    entries = [{"package_path": name, "tests": ""} for name in sorted(selected)]
    return entries


def main():
    with open("index.toml", "rb") as catalog:
        packages = tomllib.load(catalog)["packages"]
    entries = select_packages(packages, Path("changed_files.bin").read_bytes())
    # Reusable pytest evidence never exempts a package from linting.
    members = [entry["package_path"] for entry in entries]
    entries = filter_matrix(entries)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        print(f"lint_members={json.dumps(members)}", file=output)
        print(f"matrix={json.dumps(entries[:256], separators=(',', ':'))}", file=output)
        print(
            f"overflow_matrix={json.dumps(entries[256:], separators=(',', ':'))}",
            file=output,
        )
    print(f"Detected {len(entries)} packages for validation.")


if __name__ == "__main__":
    main()
