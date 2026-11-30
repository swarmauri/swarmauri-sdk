"""Check the Python versions declared by each Swarmauri project.

Run with Python >=3.11 and packaging installed. This checks declarations;
runtime compatibility is verified separately with interpreter matrix tests.
"""

from pathlib import Path
import tomllib

from packaging.specifiers import SpecifierSet
from packaging.utils import canonicalize_name

VERSIONS = ("3.10", "3.11", "3.12", "3.13", "3.14")
PYTHON_311_MINIMUM = {
    "swarmauri-agent-compacting",
    "swarmauri-conversation-compacting",
    "swarmauri-standard",
}


def main():
    root = Path(__file__).resolve().parents[1]
    count = 0
    errors = []
    for path in sorted((root / "pkgs").rglob("pyproject.toml")):
        relative = path.relative_to(root)
        if any(
            part.startswith(".") or part in {"node_modules", "test_project"}
            for part in relative.parts
        ):
            continue
        with path.open("rb") as stream:
            project = tomllib.load(stream).get("project", {})
        if not project.get("name", "").startswith("swarmauri"):
            continue
        count += 1
        declaration = project.get("requires-python", "")
        specifier = SpecifierSet(declaration)
        versions = VERSIONS
        if canonicalize_name(project["name"]) in PYTHON_311_MINIMUM:
            versions = VERSIONS[1:]
            if specifier.contains("3.10.0"):
                errors.append(f"{relative}: requires-python must exclude Python 3.10")
            if "Programming Language :: Python :: 3.10" in project.get("classifiers", []):
                errors.append(f"{relative}: remove the Python 3.10 classifier")
        for version in versions:
            if not declaration or not specifier.contains(version + ".0"):
                errors.append(f"{relative}: requires-python excludes {version}")
            classifier = f"Programming Language :: Python :: {version}"
            if classifier not in project.get("classifiers", []):
                errors.append(f"{relative}: missing {classifier}")
    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated Python support metadata for {count} Swarmauri projects.")


if __name__ == "__main__":
    main()
