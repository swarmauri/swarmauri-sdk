"""Check Python declarations in the workspace and every indexed package."""

from pathlib import Path
import tomllib

from packaging.specifiers import InvalidSpecifier, SpecifierSet

ROOT = Path(__file__).resolve().parents[1]
VERSIONS = ("3.11", "3.12", "3.13", "3.14", "3.15")
REQUIRED = SpecifierSet(">=3.11,<3.16")
PREFIX = "Programming Language :: Python :: 3."


def check_project(project):
    errors = []
    declaration = project.get("requires-python", "")
    try:
        if SpecifierSet(declaration) != REQUIRED:
            errors.append(f"expected requires-python >=3.11,<3.16, got {declaration!r}")
    except InvalidSpecifier:
        errors.append(f"invalid requires-python {declaration!r}")

    versions = {
        classifier.rsplit(" :: ", 1)[-1]
        for classifier in project.get("classifiers", [])
        if classifier.startswith(PREFIX)
    }
    for version in sorted(set(VERSIONS) - versions):
        errors.append(f"missing Python {version} classifier")
    for version in sorted(versions - set(VERSIONS)):
        errors.append(f"unexpected Python {version} classifier")
    return errors


def main():
    with (ROOT / "index.toml").open("rb") as stream:
        packages = tomllib.load(stream)["packages"]
    errors = []
    for directory in ["pkgs", *(entry["path"] for entry in packages)]:
        manifest = Path(directory) / "pyproject.toml"
        with (ROOT / manifest).open("rb") as stream:
            project = tomllib.load(stream)["project"]
        errors.extend(f"{manifest}: {error}" for error in check_project(project))
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated the workspace and {len(packages)} indexed packages.")


if __name__ == "__main__":
    main()
