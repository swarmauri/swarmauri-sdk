"""Run isolated SDK validators only on explicitly selected, trusted members."""

import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import subprocess
import tempfile
import xml.etree.ElementTree as ET
from swarmauri_toolkit_review.service import invoke

ROOT = Path(__file__).resolve().parents[2]
MEMBERS = [
    "40-standards/swarmauri_" + name
    for name in (
        "agent_missingness",
        "evaluator_missingness",
        "evaluator_package_readiness",
    )
] + ["60-plugins/swarmauri_toolkit_review"]


def verify(member):
    package = "pkgs/" + member
    name = Path(package).name
    args = {"package": package, "require_readme_check": True}

    def review():
        return invoke(ROOT, "review_package", args)

    revision = review()["context"]["subject"]["revision"]
    fingerprints = []
    reports = {}
    folder = ROOT / "pkgs/.uv-cache"
    folder.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(dir=folder) as temp:
        xml = Path(temp) / "tests.xml"
        for kind, command in (
            (
                "pytest",
                [
                    "uv",
                    "run",
                    "--package",
                    name,
                    "--directory",
                    member,
                    "pytest",
                    "-q",
                    "--junitxml",
                    str(xml),
                ],
            ),
            (
                "readme",
                [
                    "uv",
                    "run",
                    "--package",
                    name,
                    "--directory",
                    member,
                    "readme-standards",
                    "check",
                    "--root",
                    ".",
                ],
            ),
        ):
            completed = subprocess.run(
                command, cwd=ROOT / "pkgs", timeout=300, capture_output=True
            )
            if (
                completed.returncode
                or review()["context"]["subject"]["revision"] != revision
            ):
                raise RuntimeError(
                    "Failed validator or changed input: "
                    + kind
                    + " "
                    + completed.stdout.decode(errors="replace")[-600:]
                )
            if kind == "pytest":
                cases = ET.parse(xml).findall(".//testcase")
                if not any("test" in row.get("classname", "") for row in cases) or any(
                    len(row.findall("skipped")) for row in cases
                ):
                    raise RuntimeError("Missing or skipped tests")
            report = Path(temp) / (kind + ".json")
            payload = {
                "package": package,
                "revision": revision,
                "validator": kind,
                "exit_code": 0,
                "status": "pass",
                "command": command,
                "output_digest": sha256(completed.stdout).hexdigest(),
            }
            report.write_text(json.dumps(payload), encoding="utf-8")
            reports[kind] = report.relative_to(ROOT).as_posix()
            fingerprints.append(sha256(report.read_bytes()).hexdigest())
        args["reports"] = reports
        key = "SWARMAURI_REVIEW_EVIDENCE_SHA256"
        old = os.environ.get(key)
        try:
            os.environ[key] = ",".join(fingerprints)
            result = review()
        finally:
            if old is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = old
        if (
            result["verdict"] != "ready"
            or result["context"]["subject"]["revision"] != revision
        ):
            raise RuntimeError(
                str([r["criterion"]["id"] for r in result["children"] if r["finding"]])
            )
        return {
            "package": package,
            "revision": revision,
            "checks": result["counts"],
            "tests": len(cases),
            "verdict": result["verdict"],
        }


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("member", choices=MEMBERS)
    print(json.dumps(verify(parser.parse_args().member)))
