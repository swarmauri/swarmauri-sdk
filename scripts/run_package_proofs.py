"""Select and run the repository's proof-bearing package pytest suites."""

import argparse
import os
from pathlib import Path
import subprocess
import tomllib

ROOT = Path(__file__).resolve().parents[1]
PLUGIN = "swarmauri_tests_lean_proof"


def proof_packages() -> list[Path]:
    catalog = tomllib.loads((ROOT / "index.toml").read_text(encoding="utf-8"))
    packages = []
    for entry in catalog["packages"]:
        package = ROOT / entry["path"]
        manifest = package / "pyproject.toml"
        if not manifest.is_file():
            continue
        config = tomllib.loads(manifest.read_text(encoding="utf-8"))
        includes = config.get("tool", {}).get("poetry", {}).get("include", [])
        if (package / "tests/proofs").is_dir() or any(
            Path(item["path"] if isinstance(item, dict) else item).name == "proofs"
            for item in includes
        ):
            packages.append(package)
    return packages


def validation_needed(packages: list[Path], base: str, head: str) -> bool:
    if not base or not head:
        return bool(packages)
    files = subprocess.check_output(
        ["git", "diff", "--name-only", "-z", base, head], cwd=ROOT
    )
    changed = {ROOT / os.fsdecode(file) for file in files.split(b"\0") if file}
    return bool(packages) and any(
        file in {ROOT / "index.toml", Path(__file__).resolve()}
        or (ROOT / "proofs") in file.parents
        or file.suffix == ".lean"
        or any(parent.name == PLUGIN for parent in file.parents)
        or any(package in file.parents for package in packages)
        for file in changed
    )


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--needed", nargs=2, metavar=("BASE", "HEAD"))
    options = parser.parse_args()
    packages = proof_packages()
    if options.needed:
        print(str(validation_needed(packages, *options.needed)).lower())
        return
    if not packages:
        raise SystemExit("No proof-bearing packages found in index.toml")
    suites = [package / "tests/proofs" for package in packages]
    for suite in suites:
        if not any(suite.rglob("test_*.py")):
            raise SystemExit(f"No pytest proof tests in {suite}")
    subprocess.run(
        [
            "uv",
            "run",
            "--directory",
            str(ROOT / "pkgs"),
            "--package",
            PLUGIN,
            "--isolated",
            "--no-dev",
            "pytest",
            "--import-mode=importlib",
            "--strict-markers",
            "-m",
            "lean_proof",
            "--require-lean",
            "--prepare-lean",
            *map(str, suites),
        ],
        check=True,
    )


if __name__ == "__main__":
    main()
