"""Run diagnostic cases without writing inside the inspected checkout."""

import json
import subprocess
import tempfile
from pathlib import Path
from time import perf_counter
from swarmauri_toolkit_review.service import invoke
from swarmauri_evaluator_package_readiness import REGISTRY

ROOT = Path(__file__).resolve().parents[2]
PACKAGE = "pkgs/40-standards/demo"
KEY = "swarmauri.agents.Demo"
MANIFEST = '[project]\nname="demo"\n[project.entry-points."swarmauri.agents"]\nDemo="demo:Demo"'
WORKSPACE = '[tool.uv.workspace]\nmembers=["40-standards/demo"]\n[tool.uv.sources]\ndemo={workspace=true}'
REG = 'FIRST_CLASS_REGISTRY: dict={"swarmauri.agents.Demo":"demo.Demo"}'


def fixture(root):
    folder = root / PACKAGE
    folder.mkdir(parents=True)
    for name in ("LICENSE", "NOTICE", "README.md"):
        (folder / name).touch()
    (folder / "demo.py").write_text("class Demo: pass")
    (folder / "pyproject.toml").write_text(MANIFEST)
    (root / "pkgs/pyproject.toml").write_text(WORKSPACE)
    (root / "index.toml").write_text(f'[[packages]]\nname="demo"\npath="{PACKAGE}"')
    (root / REGISTRY).parent.mkdir(parents=True)
    (root / REGISTRY).write_text(REG)
    return folder


def exercise(root):
    folder = fixture(root)
    config = {"package": PACKAGE, "require_tests": False, "public": {KEY: "demo:Demo"}}

    def package(**args):
        return invoke(root, "review_package", {**config, **args})

    def gaps(report):
        return sorted(c["criterion"]["id"] for c in report["children"] if c["finding"])

    def check(category, name, actual, expected):
        yield {
            "category": category,
            "case": name,
            "actual": actual,
            "expected": expected,
            "correct": actual == expected,
        }

    mutations = [
        (
            "registration",
            "removed mapping",
            root / REGISTRY,
            "FIRST_CLASS_REGISTRY: dict={}",
            "registry:" + KEY,
        ),
        (
            "registration",
            "incorrect mapping",
            root / REGISTRY,
            REG.replace("demo.Demo", "demo.Other"),
            "registry:" + KEY,
        ),
        (
            "registration",
            "missing declaration",
            folder / "pyproject.toml",
            '[project]\nname="demo"',
            "entry:" + KEY,
        ),
        (
            "registration",
            "unresolved export",
            folder / "demo.py",
            "other = 0",
            "export:" + KEY,
        ),
        (
            "workspace",
            "missing membership",
            root / "pkgs/pyproject.toml",
            WORKSPACE.replace('"40-standards/demo"', ""),
            "workspace.member",
        ),
        (
            "workspace",
            "missing source",
            root / "pkgs/pyproject.toml",
            WORKSPACE.split("[tool.uv.sources]")[0],
            "workspace.source",
        ),
        (
            "workspace",
            "wrong path",
            root / "index.toml",
            '[[packages]]\nname="demo"\npath="other"',
            "index",
        ),
        (
            "workspace",
            "wrong name",
            root / "index.toml",
            f'[[packages]]\nname="other"\npath="{PACKAGE}"',
            "index",
        ),
    ]
    for category, name, path, value, expected in mutations:
        previous = path.read_bytes()
        path.write_text(value)
        result = package()
        yield from check(category, name, gaps(result), [expected])
        path.write_bytes(previous)
    yield from check("registration", "public", package()["verdict"], "ready")
    (root / REGISTRY).write_text("FIRST_CLASS_REGISTRY: dict={}")
    yield from check(
        "registration", "private", package(private=[KEY], public={})["verdict"], "ready"
    )
    (root / REGISTRY).write_text(REG)
    yield from check("workspace", "member", gaps(package()), [])
    yield from check("workspace", "excluded", gaps(package(excluded=True)), [])
    before = package()
    for name in ("README.md", "NOTICE", "LICENSE"):
        path = folder / name
        path.unlink()
        changed = package()
        diff = invoke(root, "compare_reviews", {"before": before, "after": changed})
        yield from check("migration", "removed " + name, diff["new"], ["file:" + name])
        path.touch()
    (root / REGISTRY).write_text("FIRST_CLASS_REGISTRY: dict={}")
    changed = package()
    yield from check(
        "migration",
        "persistent",
        invoke(root, "compare_reviews", {"before": changed, "after": package()})[
            "persistent"
        ],
        ["registry:" + KEY],
    )
    (root / REGISTRY).write_text(REG)
    verified = invoke(root, "verify_findings", {"before": changed, "current": config})
    yield from check(
        "migration", "fixed", verified["changes"]["resolved"], ["registry:" + KEY]
    )
    yield from check(
        "migration",
        "unchanged",
        invoke(root, "compare_reviews", {"before": before, "after": package()})["new"],
        [],
    )
    yield from check(
        "evidence",
        "no tests",
        gaps(package(require_tests=True)),
        ["tests.present", "validation:pytest"],
    )
    (folder / "tests").mkdir()
    (folder / "tests/test_demo.py").write_text("def test_demo(): pass")
    yield from check(
        "evidence",
        "unexecuted",
        package(require_tests=True)["verdict"],
        "indeterminate",
    )
    yield from check(
        "evidence",
        "no README report",
        package(require_readme_check=True)["verdict"],
        "indeterminate",
    )
    (root / "proof.json").write_text('{"status":"pass"}')
    yield from check(
        "evidence",
        "unsupported claim",
        package(require_tests=True, reports={"pytest": "proof.json"})["verdict"],
        "indeterminate",
    )
    yield from check("evidence", "presence only", package()["verdict"], "ready")
    yield from check(
        "evidence",
        "advisory scope",
        package(require_tests=False, require_readme_check=False)["counts"].get(
            "fail", 0
        ),
        0,
    )
    for name, params, expected in [
        ("unknown", {}, "unknown"),
        ("claimed absent", {"absent": ["task"]}, "reported absent"),
        ("absent path", {"supplied": {"task": "absent"}}, "artifact missing"),
        ("stale path", {"supplied": {"task": "old.xml"}}, "artifact missing"),
        (
            "artifact",
            {"supplied": {"task": "index.toml"}},
            "artifact present, content unverified",
        ),
        (
            "source",
            {"supplied": {"task": REGISTRY}},
            "artifact present, content unverified",
        ),
    ]:
        report = invoke(root, "review_work", {"requirements": ["task"], **params})
        yield from check("work", name, report["observations"]["task"], expected)
    for name, rows, expected in [
        ("absent", [{"a": 0}], 50),
        ("null", [{"a": None, "b": 1}], 50),
        ("uneven", [{"a": 1}, {"a": 2, "b": 3}], 25),
        ("all absent", [{}], 100),
        ("false", [{"a": False, "b": 0}], 0),
        ("nested", [{"a": [], "b": ""}], 0),
    ]:
        detail = invoke(
            root,
            "review_missingness",
            {"kind": "data", "inputs": {"data": rows, "fields": ["a", "b"]}},
        )
        yield from check("data", name, detail["report"]["percentage"], expected)


def git(*args):
    return subprocess.check_output(["git", *args], cwd=ROOT)


def historical():
    """Replay pinned source snapshots for diagnostics, without executing them."""
    for family in (
        "agent_skill",
        "agent_wimse",
        "metric_euclidean",
        "evaluator_subprocess",
        "measurement_missingness",
        "agent_realtime",
    ):
        package = "pkgs/40-standards/swarmauri_" + family
        revisions = (
            git("log", "--no-merges", "-4", "--format=%H", "6a788f1d7", "--", package)
            .decode()
            .splitlines()
        )
        for revision in revisions:
            with tempfile.TemporaryDirectory() as tmp:
                root = Path(tmp)
                names = (
                    git(
                        "ls-tree",
                        "-r",
                        "--name-only",
                        revision,
                        "--",
                        package,
                        REGISTRY,
                        "index.toml",
                        "pkgs/pyproject.toml",
                        "AGENTS.md",
                    )
                    .decode()
                    .splitlines()
                )
                for name in names:
                    if ".." in Path(name).parts or not (
                        root / name
                    ).resolve().is_relative_to(root.resolve()):
                        raise ValueError(name)
                    (root / name).parent.mkdir(parents=True, exist_ok=True)
                    (root / name).write_bytes(git("show", revision + ":" + name))
                result = invoke(root, "review_package", {"package": package})
                yield {
                    "package": package,
                    "revision": revision,
                    "verdict": result["verdict"],
                    "findings": [
                        [row["criterion"]["id"], row["outcome"]]
                        for row in result["children"]
                        if row["finding"]
                    ],
                }


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser()
    parser.add_argument("--history", action="store_true")
    args = parser.parse_args()
    start = perf_counter()
    with tempfile.TemporaryDirectory() as tmp:
        cases = list(exercise(Path(tmp)))
    historical_cases = list(historical()) if args.history else []
    print(
        json.dumps(
            {
                "diagnostics": cases,
                "history": historical_cases,
                "seconds": perf_counter() - start,
            },
            indent=2,
        )
    )
    if len(cases) != 36 or not all(row["correct"] for row in cases):
        raise SystemExit(1)
