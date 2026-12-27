#!/usr/bin/env python3
"""Verify required files and metadata for all packages.

The script checks each package under ``pkgs/`` for:
- Apache 2.0 ``LICENSE`` file
- ``NOTICE`` file
- ``README.md`` for legacy packages with Swarmauri SVG header and standard badges
- ``pyproject.toml`` listing Jacob Stewart as author
- ``pyproject.toml`` declaring Apache 2.0 license

A markdown report is printed. The script exits with a non-zero status if any
checks fail.
"""

from __future__ import annotations

import argparse
from collections import Counter
import re
import sys
from pathlib import Path

try:  # Python >=3.11
    import tomllib  # type: ignore[attr-defined]
except ModuleNotFoundError:  # pragma: no cover - fallback for Python <3.11
    import tomli as tomllib  # type: ignore

REPO_ROOT = Path(__file__).resolve().parent.parent


def iter_packages(pkgs_dir: Path) -> list[Path]:
    """Yield directories containing a ``pyproject.toml`` under ``pkgs``."""
    packages: list[Path] = []
    for pyproject in pkgs_dir.rglob("pyproject.toml"):
        if pyproject.parent == pkgs_dir:
            # Skip monorepo pyproject
            continue
        packages.append(pyproject.parent)
    return packages


def has_apache_license(pkg_dir: Path) -> bool:
    license_file = pkg_dir / "LICENSE"
    if not license_file.is_file():
        return False
    text = license_file.read_text(encoding="utf-8", errors="ignore")
    return "Apache License" in text and "Version 2.0" in text


def has_notice(pkg_dir: Path) -> bool:
    notice = pkg_dir / "NOTICE"
    return notice.is_file()


def readme_has_header_and_badges(
    repo_root: Path, pkg_dir: Path, project_name: str
) -> bool | None:
    readme = pkg_dir / "README.md"
    if not readme.is_file():
        return False
    text = readme.read_text(encoding="utf-8", errors="ignore")
    if "<!-- readme-standards:begin branding -->" in text:
        # The shared README workflow owns migrated packages.
        return None
    header_ok = "assets/swarmauri.brand.theme.svg" in text
    rel_path = pkg_dir.relative_to(repo_root).as_posix()
    badge_patterns = [
        f"https://img.shields.io/pypi/dm/{project_name}",
        f"https://hits.sh/github.com/swarmauri/swarmauri-sdk/tree/master/{rel_path}.svg",
        f"https://img.shields.io/pypi/pyversions/{project_name}",
        f"https://img.shields.io/pypi/l/{project_name}",
        f"https://img.shields.io/pypi/v/{project_name}?label={project_name}&color=green",
    ]
    badges_ok = all(pat in text for pat in badge_patterns)
    return header_ok and badges_ok


def parse_pyproject(pkg_dir: Path) -> tuple[str, bool, bool]:
    pyproject = pkg_dir / "pyproject.toml"
    with pyproject.open("rb") as f:
        data = tomllib.load(f)
    project = data.get("project", {})
    name = project.get("name", pkg_dir.name)
    authors = project.get("authors", [])
    author_ok = any(
        isinstance(a, dict) and a.get("email") == "jacob@swarmauri.com"
        for a in authors
    )
    license_field = project.get("license")
    license_ok = False
    if isinstance(license_field, str):
        license_ok = "Apache" in license_field and "2.0" in license_field
    elif isinstance(license_field, dict):
        if "text" in license_field and isinstance(license_field["text"], str):
            txt = license_field["text"]
            license_ok = "Apache" in txt and "2.0" in txt
        elif "file" in license_field and isinstance(
            license_field["file"], str
        ):
            lf = pkg_dir / license_field["file"]
            if lf.is_file():
                txt = lf.read_text(encoding="utf-8", errors="ignore")
                license_ok = "Apache License" in txt and "Version 2.0" in txt
    return name, author_ok, license_ok


def build_report(rows: list[dict]) -> str:
    header = (
        "| Package | Directory | LICENSE | NOTICE | README | Author | "
        "Pyproject License |\n"
        "|---|---|---|---|---|---|---|\n"
    )
    lines = []
    for r in rows:

        def mark(ok: bool | None) -> str:
            if ok is None:
                return "README standards"
            return "✅" if ok else "❌"

        lines.append(
            f"| {r['name']} | {r['directory']} | {mark(r['license_file'])} | "
            f"{mark(r['notice_file'])} | {mark(r['readme'])} | "
            f"{mark(r['author'])} | "
            f"{mark(r['license_pyproject'])} |"
        )
    return header + "\n".join(lines) + "\n"


def collect_rows(repo_root: Path) -> list[dict]:
    rows = []
    for pkg in sorted(iter_packages(repo_root / "pkgs")):
        name, author_ok, license_pyproject_ok = parse_pyproject(pkg)
        rows.append(
            {
                "name": name,
                "directory": pkg.relative_to(repo_root).as_posix(),
                "license_file": has_apache_license(pkg),
                "notice_file": has_notice(pkg),
                "readme": readme_has_header_and_badges(repo_root, pkg, name),
                "author": author_ok,
                "license_pyproject": license_pyproject_ok,
            }
        )
    return rows


def failures(rows: list[dict]) -> set[tuple[str, str]]:
    return {
        (row["directory"], key)
        for row in rows
        for key, value in row.items()
        if value is False
    }


def baseline_failures(
    rows: list[dict], baseline_rows: list[dict]
) -> set[tuple[str, str]]:
    """Match moved projects by distribution name when the match is unique."""

    def project_name(row: dict) -> str:
        return re.sub(r"[-_.]+", "-", row["name"]).lower()

    current_counts = Counter(map(project_name, rows))
    baseline_counts = Counter(map(project_name, baseline_rows))
    current_paths = {
        project_name(row): row["directory"]
        for row in rows
        if current_counts[project_name(row)] == 1
    }
    moved_paths = {
        row["directory"]: current_paths[project_name(row)]
        for row in baseline_rows
        if baseline_counts[project_name(row)] == 1
        and project_name(row) in current_paths
    }
    return {
        (moved_paths.get(directory, directory), check)
        for directory, check in failures(baseline_rows)
    }


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument(
        "--baseline",
        type=Path,
        help="Only fail on regressions against this repository checkout.",
    )
    args = parser.parse_args()
    rows = collect_rows(REPO_ROOT)
    violations = failures(rows)
    if args.baseline is not None:
        if not (args.baseline / "pkgs/pyproject.toml").is_file():
            parser.error("--baseline must point to a Swarmauri SDK checkout")
        violations -= baseline_failures(rows, collect_rows(args.baseline))
    print(build_report(rows))
    if violations:
        for directory, check in sorted(violations):
            print(f"{directory}: failed {check}", file=sys.stderr)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
