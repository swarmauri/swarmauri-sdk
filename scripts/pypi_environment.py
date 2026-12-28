"""Check the selected PyPI environment before version changes or publication."""

import json
import os
from pathlib import Path
import re
import subprocess
import tomllib
from urllib.error import HTTPError
from urllib.request import urlopen

GATE = "pypi-new-package-approval"
SHARED = "pypi-trusted-publishing"
ARCHIVED = {"990_deprecated_unpublished", "999_deprecated_dead"}


ARCHIVED = {"990_deprecated_unpublished", "999_deprecated_dead"}
PENDING = "997_deprecated_pending_migration"


def routine_release(member: str) -> bool:
    layer = member.split("/", 1)[0]
    return layer not in ARCHIVED and layer != PENDING


def package_name(member: str, *, batch: bool = False) -> str:
    if not re.fullmatch(
        r"[A-Za-z0-9_-][A-Za-z0-9_.-]*(/[A-Za-z0-9_-][A-Za-z0-9_.-]*)+", member
    ):
        raise ValueError("Expected a relative package member under pkgs")
    root = Path("pkgs").resolve()
    manifest = root / member / "pyproject.toml"
    if not manifest.resolve().is_relative_to(root):
        raise ValueError("Package manifest must stay under pkgs")
    layer = manifest.resolve().relative_to(root).parts[0]
    if layer in ARCHIVED or (batch and layer == PENDING):
        raise ValueError(f"Cannot publish {member} through this release path")
    with manifest.open("rb") as stream:
        project = tomllib.load(stream)["project"]
    if layer == PENDING and "Development Status :: 7 - Inactive" not in project.get(
        "classifiers", []
    ):
        raise ValueError("Migration releases must mark the distribution inactive")
    name = project["name"]
    if not re.fullmatch(r"[A-Za-z0-9](?:[A-Za-z0-9._-]*[A-Za-z0-9])?", name):
        raise ValueError("Invalid distribution name")
    return name


def target_for(name: str, scoped: bool, mode: str) -> str:
    if not scoped:
        return SHARED
    if mode != "trusted":
        raise ValueError("project_scoped requires publish_mode=trusted")
    target = "pypi-" + re.sub(r"[-_.]+", "-", name).lower()
    if target in {GATE, SHARED}:
        raise ValueError("Package name conflicts with a reserved environment")
    return target


def has_reviewers(name: str) -> bool:
    repo = os.environ["GITHUB_REPOSITORY"]
    response = subprocess.check_output(
        ["gh", "api", f"repos/{repo}/environments/{name}"], text=True
    )
    environment = json.loads(response)
    if environment["name"].lower() != name:
        raise ValueError("Unexpected publishing environment")
    return any(
        rule["type"] == "required_reviewers" and bool(rule.get("reviewers"))
        for rule in environment["protection_rules"]
    )


def needs_gate(target: str, new_package: bool) -> bool:
    # Always look up the target, even for first releases. Missing environments
    # and failed API calls must stop the workflow before a deployment job starts.
    protected = has_reviewers(target)
    if not new_package and protected:
        return False
    if not has_reviewers(GATE):
        raise RuntimeError("The shared PyPI approval gate requires reviewers")
    return True


def is_new(name: str) -> bool:
    try:
        with urlopen(f"https://pypi.org/pypi/{name}/json", timeout=20) as response:
            if response.status != 200:
                raise RuntimeError("Unexpected response from PyPI")
    except HTTPError as exc:
        if exc.code != 404:
            raise
        return True
    return False


def main() -> None:
    name = package_name(os.environ["MEMBER"])
    target = target_for(
        name, os.environ["PROJECT_SCOPED"] == "true", os.environ["PUBLISH_MODE"]
    )
    new_package = is_new(name)
    if new_package and os.environ["MEMBER"].split("/", 1)[0] == PENDING:
        raise ValueError("A migration release requires an existing PyPI project")
    gate = needs_gate(target, new_package)
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        print(f"package_name={name}", file=output)
        print(f"publish_environment={target}", file=output)
        print(f"requires_approval={str(gate).lower()}", file=output)
        print(f"new_package={str(new_package).lower()}", file=output)
    print(f"Deployment environment {target}, shared approval required: {gate}")


if __name__ == "__main__":
    main()
