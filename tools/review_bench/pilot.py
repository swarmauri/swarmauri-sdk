"""Advisory source reviews in workspace order, no target code execution."""

import json
import tomllib
from pathlib import Path
import sys
from swarmauri_toolkit_review.service import invoke

root = Path(__file__).resolve().parents[2]
workspace = tomllib.loads((root / "pkgs/pyproject.toml").read_text(encoding="utf-8"))
members = [
    x
    for x in workspace["tool"]["uv"]["workspace"]["members"]
    if x.startswith("40-standards/swarmauri_")
][:20]
rows = []
for member in members:
    request = {"package": "pkgs/" + member, "require_tests": False}
    result = invoke(root, "review_package", request)
    rows.append(
        {
            "package": member,
            "revision": result["context"]["subject"]["revision"],
            "scope": "Static package integration only",
            "verdict": result["verdict"],
            "observations": [
                [
                    r["criterion"]["id"],
                    r["outcome"],
                    r["observation"]["value"],
                    r["finding"]["action"] if r["finding"] else "",
                ]
                for r in result["children"]
            ],
        }
    )
Path(sys.argv[1]).write_text(json.dumps(rows, indent=1), encoding="utf-8")
