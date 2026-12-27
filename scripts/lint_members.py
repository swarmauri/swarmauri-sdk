"""Check all selected workspace members in two read-only Ruff invocations."""

import json
import os
from pathlib import Path
import subprocess


def lint_members(members: list[str], *, discover_config: bool = False) -> int:
    if not isinstance(members, list):
        raise ValueError("Expected a JSON list of workspace members")
    if not members:
        return 0

    root = Path("pkgs").resolve()
    paths = []
    for member in dict.fromkeys(members):
        path = (root / member).resolve()
        if (
            path == root
            or not path.is_relative_to(root)
            or not (path / "pyproject.toml").is_file()
        ):
            raise ValueError(f"Invalid workspace member: {member}")
        paths.append(str(path.relative_to(root)))

    config = [] if discover_config else ["--config", "pyproject.toml"]
    status = 0
    for command in (["format", "--check"], ["check", "--no-fix"]):
        result = subprocess.run(["ruff", *command, *config, "--", *paths], cwd=root)
        status = result.returncode or status
    return status


if __name__ == "__main__":
    raise SystemExit(
        lint_members(
            json.loads(os.environ["MEMBERS_JSON"]),
            discover_config=os.getenv("DISCOVER_CONFIG") == "true",
        )
    )
