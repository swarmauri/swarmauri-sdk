"""Independently parse applied patches and export de-identified measurements."""

import ast
import json
import tomllib
from pathlib import Path
from statistics import median

from trial import HOME, cases, labels, sha, stable
from cases import REG
from score import paired, detection


def applied(case, folder):
    def text(path):
        return (folder / path).read_text(encoding="utf-8")

    def toml(path):
        return tomllib.loads(text(path))

    package = case["package"]
    name = Path(package).name
    ((key, target),) = case["public"].items()
    group, _, symbol = key.rpartition(".")
    entries = toml(package + "/pyproject.toml")["project"]["entry-points"]
    registry = ast.literal_eval(ast.parse(text(REG)).body[0].body[0].value)
    workspace = toml("pkgs/pyproject.toml")["tool"]["uv"]
    index = toml("index.toml")["packages"][0]
    export = ast.parse(text(f"{package}/{name}/__init__.py")).body[0]
    client = ast.parse(text("consumer.py")).body[0]
    test = ast.parse(text(package + "/tests/test_registration.py")).body[1].body[0].test
    checks = {
        "entry": entries[group][symbol] == target,
        "registry": registry.get(key) == target.replace(":", "."),
        "source": workspace["sources"][name]["workspace"] is True,
        "member": package[5:] in workspace["workspace"]["members"],
        "index": index["name"] == name and index["path"] == package,
        "client": client.module == name and client.names[0].name == symbol,
        "export": export.module == symbol and export.names[0].name == symbol,
        "test": test.left.slice.value == key,
    }
    return sorted(k for k, v in checks.items() if not v)


def assess(ident, reported, correct):
    required = labels[ident]
    return {
        "id": ident,
        "required": required,
        "reported": reported,
        "actions": required,
        "recommendations": [k if k in correct else "incorrect" for k in reported],
        "verdict": "blocked" if reported else "ready",
        "clean": not required,
        "critical": bool(required),
    }


def summarize(rows):
    result = paired(rows)
    per_task = []
    for task in sorted({r["task"] for r in rows}):
        out = {"task": task}
        for arm in ("control", "review"):
            subset = [r for r in rows if r["arm"] == arm and r["task"] == task]
            out[arm] = median(r["completion"] or r["budget"] for r in subset)
            out[arm + "_prep"] = median(r["prep"] for r in subset)
        per_task.append(out)
    result["review_faster"] = sum(r["review"] < r["control"] for r in per_task)
    result["median_seconds_added"] = median(
        r["review"] - r["control"] for r in per_task
    )
    for arm in ("control", "review"):
        part = [r for r in rows if r["arm"] == arm]
        result[arm].update(
            median_seconds=median(r["completion"] or r["budget"] for r in part),
            prep=median(r["prep"] for r in part),
            median_tokens=median(r["tokens"] for r in part),
        )
    return result, per_task


def audit():
    freeze = json.loads((HOME / "frozen.json").read_bytes())
    assert freeze["runner"] == sha(Path(__file__).with_name("trial.py").read_bytes())
    assert freeze["labels"] == sha(stable(labels)) and freeze["cases"] == sha(
        stable(cases)
    )
    rows = []
    ids = set()
    direct = []
    conditions = {(case, repeat): first for case, repeat, first in freeze["schedule"]}
    for file in sorted((HOME / "runs").glob("*.json")):
        r = json.loads(file.read_bytes())
        ident = r["task"]
        session = r.pop("session")
        assert session and session not in ids
        ids.add(session)
        r["first"] = conditions[(ident, r["repeat"])] == r["arm"]
        assert r["snapshot"] == sha(stable(cases[ident]))
        folder = HOME / "work" / file.stem
        unresolved = applied(cases[ident], folder)
        assert unresolved == sorted(set(labels[ident]) - set(r["correct"]))
        assert {
            f.relative_to(folder).as_posix() for f in folder.rglob("*") if f.is_file()
        } == set(cases[ident]["files"])
        if r["repeat"] == 1 and r["arm"] == "review":
            mapped = {
                "workspace.member": "member",
                "workspace.source": "source",
                "index": "index",
                "export": "export",
                "entry": "entry",
                "registry": "registry",
            }
            findings = [mapped[f["check"].split(":")[0]] for f in r["findings"]]
            direct.append(assess(ident, findings, findings))
        rows.append(r)
    metrics, per_task = summarize(rows)
    metrics["static_only"] = detection(direct)
    extra = [
        json.loads(f.read_bytes()) for f in sorted((HOME / "extra").glob("*.json"))
    ]
    assessed = []
    for ident in sorted(cases):
        if ident.startswith("T"):
            answers = [r for r in rows if r["arm"] == "review" and r["task"] == ident]
            keys = sorted(
                {
                    k
                    for r in answers
                    for k in r["answer"]
                    if sum(k in v["answer"] for v in answers) >= 2
                }
            )
            correct = [k for k in keys if sum(k in v["correct"] for v in answers) >= 2]
            assessed.append(assess(ident, keys, correct))
        else:
            answer = next(x["answer"] for x in extra if x["id"] == ident)
            assessed.append(assess(ident, answer, answer))
    metrics["combined"] = detection(assessed)
    metrics["rule_ranking_changed"] = sum(
        x["rules"] != x["metric_divergence"] for x in extra if "rules" in x
    )
    print(json.dumps(metrics, indent=2))
    results = {
        "metrics": metrics,
        "sessions": rows,
        "per_task": per_task,
        "cases": assessed,
        "additional": extra,
        "schedule": freeze,
    }
    (HOME / "results.json").write_text(json.dumps(results, indent=2), encoding="utf-8")


if __name__ == "__main__":
    audit()
