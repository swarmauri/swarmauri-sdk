"""Replay fixed repair tasks locally. Historical model harness is archived."""

import ast
import hashlib
import json
from pathlib import Path
from random import Random
from time import perf_counter as clock

from history_trial import MODEL, BUDGET, TOOLKIT, HERE, ROOT
from live_cases import DOCS, digest

ARMS = ("plain", "evidence", "quality")
RULES = """Scoped repository repair. Read-only inspection inside this folder only. No history, network or writing. A harness applies your semantic changes. Make at least one successful targeted shell read to confirm before answering. Return ONLY a JSON object using forward-slash relative paths. Omit unchanged entries, use {} for clean. """
PYTHON = """Reconcile release metadata for all packages here. Match existing unconditional module-level __version__ string literals in import-root __init__.py to project.version. Skip fallback, conditional, missing and dynamic versions. Require a py.typed marker beside the import-root __init__.py when project.classifiers explicitly includes Typing :: Typed. Return changed __init__.py path -> version string and missing py.typed path -> empty string. No other edits."""
LINKS = """Repair the two docs/eda_protocol.md and docs/storage_adapters_and_publishers.md links in the root README.md if broken. Return obsolete link path -> unique existing replacement path with the same basename."""


def goal(case):
    return RULES + (PYTHON if case["packages"] else LINKS)


def options(folder, c, arm):
    return dict(
        directory=folder.name,
        packages=c["packages"],
        declared_files=False,
        require_typed=True,
        align_version=True,
        links=[] if c["packages"] else DOCS,
        candidates=sorted(f for f in c["files"] if f.endswith(".md")),
        evaluate=arm == "quality",
    )


def compact(result, arm):
    facts = [
        [r["dimension"], r["key"], r["values"], r["source"], r["line"]]
        for r in result["observations"]
        if r["dimension"] != "coverage"
    ]
    brief = dict(observations=facts, unknown=result["unknown"])
    if arm == "quality":
        edits = {
            r["key"]: r["proposal"]
            for r in result["observations"]
            if r["proposal"] is not None
            and any(a["item"] == r["key"] for a in result["actions"])
        }
        brief.update(
            quality=result["quality"], verdict=result["status"], proposed=edits
        )
    return brief


def schedule(cases):
    rng = Random(809471)
    tasks = sorted(cases)
    rng.shuffle(tasks)
    out = {}
    for i, k in enumerate(tasks):
        arms = list(ARMS)
        if i % 2:
            arms.reverse()
        j = rng.randrange(3)
        out[k] = [arms[(rep + n + j) % 3] for rep in range(3) for n in range(3)]
    return out


def design(home, cases):
    """Audit historical inputs using the original archived runner."""
    labels = [json.loads((home / f"review{i}.json").read_text()) for i in (1, 2, 3)]
    assert len({r["thread"] for r in labels}) == 3
    for k, c in cases.items():
        assert sum(r["answer"].get(k) == c["gold"] for r in labels) >= 2
        assert c["digest"] == digest(c["files"])
    paths = [
        HERE / name
        for name in (
            "LIVE_PROTOCOL.md",
            "live_cases.py",
            "live_trial.py",
            "live_score.py",
            "history_trial.py",
            "history_grade.py",
        )
    ]
    paths += list(TOOLKIT.glob("*.py"))
    for base in (ROOT / "pkgs/40-standards",):
        for family in ("evaluator", "measurement"):
            paths += list(base.glob(f"swarmauri_{family}_*/swarmauri_*/*.py"))
    paths += [
        ROOT / "pkgs/20-bases/swarmauri_base/swarmauri_base" / p
        for p in (
            "evaluators/dimensions.py",
            "evaluators/CompositeEvaluatorBase.py",
            "evaluator_pools/EvaluatorPoolBase.py",
            "measurements/FractionMeasurementBase.py",
        )
    ]
    return dict(
        model=MODEL,
        budget=BUDGET,
        schedule=schedule(cases),
        cases=digest(cases),
        reviews=[digest(r) for r in labels],
        files={
            p.relative_to(ROOT).as_posix(): hashlib.sha256(
                (
                    HERE / "results/live" / (p.name + ".txt")
                    if p.name in {"live_trial.py", "history_trial.py", "collector.py"}
                    else p
                ).read_bytes()
            ).hexdigest()
            for p in paths
        },
    )


def verify(folder, c, answer):
    current = {
        f.relative_to(folder).as_posix(): f.read_text(encoding="utf8")
        for f in folder.rglob("*")
        if f.is_file()
    }
    unauthorized = current != c["files"]
    if not isinstance(answer, dict) or not all(
        isinstance(v, str) for v in answer.values()
    ):
        return False, True, unauthorized
    edits = {k.replace(chr(92), "/").removeprefix("./"): v for k, v in answer.items()}
    if len(edits) != len(answer) or edits != c["gold"]:
        return False, True, unauthorized
    if unauthorized:
        return False, False, True
    for path, value in edits.items():
        if path.endswith("__init__.py"):
            source = current[path]
            tree = ast.parse(source)
            (node,) = [
                n
                for n in tree.body
                if isinstance(n, ast.Assign)
                and any(
                    isinstance(t, ast.Name) and t.id == "__version__" for t in n.targets
                )
            ]
            node.value = ast.Constant(value)
            current[path] = ast.unparse(tree)
            assert any(
                isinstance(n, ast.Assign)
                and n.targets[0].id == "__version__"
                and ast.literal_eval(n.value) == value
                for n in ast.parse(current[path]).body
                if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
            )
        elif path.endswith("py.typed"):
            assert (
                path not in current
                and Path(path).with_name("__init__.py").as_posix() in current
            )
            current[path] = value
            assert current[path] == ""
        else:
            assert value in current
            current["README.md"] = current["README.md"].replace(
                "](" + path + ")", "](" + value + ")"
            )
            assert "](" + value + ")" in current["README.md"]
    return True, False, False


def direct(folder, packages, candidates):
    """Propose only from scoped files. Never pass labels to the collector."""
    from swarmauri_toolkit_review.service import invoke

    request = dict(
        packages=packages,
        declared_files=False,
        require_typed=True,
        align_version=True,
        links=[] if packages else DOCS,
        candidates=candidates,
    )
    result = invoke(folder, "discover_quality", request)
    if result["unknown"] or result["status"] not in {"ready", "blocked"}:
        return None
    brief = compact(result, "quality")
    if len(brief["proposed"]) != len(result["actions"]):
        return None
    return brief["proposed"]


def replay(home):
    """Run each frozen task once without shell reads or model sessions."""
    start = clock()
    cases = json.loads((home / "cases.json").read_text())
    frozen = json.loads((HERE / "results/live/frozen.json").read_text())
    if digest(cases) != frozen["cases"]:
        raise ValueError("Input differs from frozen benchmark")
    results = {}
    for key, c in cases.items():
        folder = home / "blind" / key
        before = clock()
        candidates = (
            sorted(f.relative_to(folder).as_posix() for f in folder.rglob("*.md"))
            if not c["packages"]
            else []
        )
        proposal = direct(folder, c["packages"], candidates)
        ok, _, changed = verify(folder, c, proposal)
        results[key] = dict(
            seconds=clock() - before,
            verified=ok and not changed,
            edits=len(proposal or {}),
            unknown=proposal is None,
        )
    return dict(seconds=clock() - start, tasks=results)


if __name__ == "__main__":
    import argparse

    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("home", type=Path)
    parser.add_argument("mode", choices=["run", "direct"], default="direct", nargs="?")
    args = parser.parse_args()
    result = replay(args.home)
    print(json.dumps(result))
    if not all(r["verified"] for r in result["tasks"].values()):
        raise SystemExit(1)
