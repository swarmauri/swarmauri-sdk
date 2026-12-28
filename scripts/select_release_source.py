"""Select a publication commit only from a reviewed plan on master."""

import json
import os
import re
from pathlib import Path

from pypi_environment import package_name


def release_source() -> str:
    plan = os.environ.get("RELEASE_PLAN", "")
    if not plan:
        return os.environ["GITHUB_SHA"]
    if os.environ["SAFE_MODE"] != "true":
        raise ValueError(
            "Planned releases require master, preserve and scoped trusted mode"
        )
    if not re.fullmatch(r"[a-z0-9][a-z0-9-]{0,79}", plan):
        raise ValueError("Invalid release plan name")
    path = Path(".github/release-plans") / f"{plan}.json"
    if path.is_symlink() or not path.resolve().is_relative_to(Path.cwd().resolve()):
        raise ValueError("Invalid release plan path")
    manifest = json.loads(path.read_text(encoding="utf-8"))
    member = os.environ["MEMBER"]
    members = manifest["members"]
    if not isinstance(members, list) or member not in members:
        raise ValueError("Member not approved by this release plan")
    package_name(member)
    sha = manifest["source"]
    if not re.fullmatch(r"[0-9a-f]{40}", sha):
        raise ValueError("Release plans must pin a complete commit ID")
    return sha


if __name__ == "__main__":
    with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
        print(f"sha={release_source()}", file=output)
