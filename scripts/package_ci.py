"""Build package test matrices for changed files."""

import json
import os
import sys
import tomllib
from pathlib import Path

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

    entries = [{"package_path": name, "tests": ""} for name in sorted(selected)]
    return entries


MATRICES = ("matrix", "overflow_matrix", "matrix_3", "matrix_4")


def member_changes(packages, members):
    eligible = {
        Path(p["path"]).relative_to("pkgs").as_posix()
        for p in packages
        if p["layer"] not in ARCHIVED
    }
    if (
        not isinstance(members, list)
        or not members
        or any(not isinstance(m, str) or m not in eligible for m in members)
    ):
        raise ValueError("Expected a nonempty array of active catalog members")
    return b"".join(os.fsencode(f"pkgs/{m}/pyproject.toml") + b"\0" for m in members)


def main():
    with open("index.toml", "rb") as catalog:
        packages = tomllib.load(catalog)["packages"]
    if sys.argv[1:] == ["--write-members"]:
        changes = member_changes(packages, json.loads(os.environ["MEMBERS_JSON"]))
        Path("changed_files.bin").write_bytes(changes)
        return
    entries = select_packages(packages, Path("changed_files.bin").read_bytes())
    remaining = filter_matrix(entries)
    print(
        f"Selected {len(entries)}, reused {len(entries) - len(remaining)}, testing {len(remaining)} packages."
    )
    if len(remaining) > 256 * len(MATRICES):
        raise SystemExit("More jobs than available matrices. Add a validation matrix.")
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        # Prior pytest evidence never exempts a selected package from lint.
        members = [entry["package_path"] for entry in entries]
        print(f"lint_members={json.dumps(members)}", file=output)
        for i, name in enumerate(MATRICES):
            chunk = remaining[i * 256 : (i + 1) * 256]
            print(f"{name}={json.dumps(chunk, separators=(',', ':'))}", file=output)


if __name__ == "__main__":
    main()
