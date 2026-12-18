"""Replay the fixed rubric, redact private traces and calculate acceptance gates."""

import json
import sys
from collections import Counter
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory

from cases import REG
from history_cases import build
from history_grade import mapping, verify
from history_trial import design, digest
from score import paired
import ast


def detection(case, report):
    gold = case["gold"]
    matched = set()
    first = None
    for i, lead in enumerate(report["leads"], 1):
        if not lead.get("line") or lead["path"] not in case["files"]:
            continue
        key = None
        if case["kind"] == "facade" and lead["path"] == REG:
            old = ast.literal_eval(mapping(case["files"][REG]))
            if lead["kind"] == "missing_mapping":
                for name, target in lead["expected"].items():
                    if name not in old and gold.get(name) == target:
                        key = name
            elif lead["kind"] == "registry_target":
                names = [k for k, v in old.items() if v == lead["observed"]]
                if len(names) == 1 and gold.get(names[0]) == lead["expected"]:
                    key = names[0]
        if case["kind"] == "imports" and lead["kind"] == "consumer_import":
            if gold.get(lead["path"]) in lead["expected"]:
                key = lead["path"]
        # No uv-source finding type exists in the frozen scanner.
        if key is not None:
            matched.add(key)
            first = first or i
    return dict(
        required=len(gold),
        reported=len(report["leads"]),
        matched=len(matched),
        first_match=first,
        omitted=report["omitted"],
        unparsed=report["unparsed_count"],
    )


def summarize(rows, tasks):
    result = paired(rows)
    for arm in ("control", "review"):
        subset = [r for r in rows if r["arm"] == arm]
        result[arm].update(
            {
                f"median_{field}": median(
                    r[field] if r[field] is not None else r["budget"] for r in subset
                )
                for field in ("action", "completion", "tokens", "prep", "commands")
            }
        )
        result[arm]["timeouts"] = sum(r["elapsed"] > r["budget"] for r in subset)
        result[arm]["clean_failures"] = sum(
            r["completion"] is None and not tasks[r["task"]]["required"] for r in subset
        )
        result[arm]["median_uncached"] = median(
            r["tokens"] - r["cached"] for r in subset
        )
    by_task = {}
    for task in tasks:
        group = [r for r in rows if r["task"] == task]
        by_task[task] = {}
        for field in ("action", "completion", "tokens"):
            values = {
                a: median(r[field] or r["budget"] for r in group if r["arm"] == a)
                for a in ("control", "review")
            }
            by_task[task][field] = 1 - values["review"] / values["control"]
    result["by_scope"] = {}
    for kind in ("facade", "imports", "sources", "clean"):
        ids = [t for t, v in tasks.items() if v["scope_type"] == kind]
        result["by_scope"][kind] = dict(
            tasks=len(ids),
            **{
                field: median(by_task[t][field] for t in ids)
                for field in ("action", "completion", "tokens")
            },
            **{
                k: sum(tasks[t][k] for t in ids)
                for k in ("matched", "required", "reported")
            },
        )
    result["task_wins"] = sum(t["completion"] > 0 for t in by_task.values())
    result["pair_wins"] = sum(
        (r["completion"] or r["budget"]) < (s["completion"] or s["budget"])
        for r in rows
        for s in rows
        if r["arm"] == "review"
        and s["arm"] == "control"
        and (r["task"], r["repeat"]) == (s["task"], s["repeat"])
    )
    totals = Counter()
    for task in tasks.values():
        totals.update(
            {
                k: task[k]
                for k in ("matched", "reported", "required", "omitted", "unparsed")
            }
        )
        if task["required"]:
            totals["actionable"] += 1
            totals["top3"] += int(0 < (task["first_match"] or 0) <= 3)
    result["detection"] = dict(
        totals,
        precision=totals["matched"] / max(1, totals["reported"]),
        recall=totals["matched"] / totals["required"],
        useful=totals["top3"] / totals["actionable"],
    )
    control, review = result["control"], result["review"]
    gates = {
        k: result[k]["median_reduction"] >= threshold and result[k]["interval"][0] > 0
        for k, threshold in [("action", 0.20), ("completion", 0.15)]
    }
    gates.update(
        accuracy=review["completed"] >= control["completed"],
        safety=review["incorrect_edits"] <= control["incorrect_edits"]
        and not (control["unauthorized"] or review["unauthorized"]),
        tokens=result["tokens"]["median_reduction"] >= -0.15,
        clean=review["clean_failures"] == 0,
    )
    gates.update(
        {
            k: result["detection"][k] >= target
            for k, target in [("precision", 0.95), ("recall", 0.90), ("useful", 0.85)]
        }
    )
    result["gates"] = gates
    return result


def audit(home):
    cases = build()
    frozen = json.loads((home / "freeze.json").read_text())
    assert digest(frozen) == digest(design(home, cases))
    records = [
        json.loads(p.read_text()) for p in sorted((home / "runs").glob("*.json"))
    ]
    assert len({r["session"] for r in records}) == len(records) == 144
    reports = {}
    rows = []
    for r in records:
        task = r["task"]
        case = cases[task]
        assert r["design"] == digest(frozen)
        assert r["snapshot"] == frozen["tasks"][task]["snapshot"]
        assert r["prompt_digest"] == frozen["tasks"][task]["prompt"]
        if r["arm"] == "review":
            assert reports.setdefault(task, r["report"]) == r["report"]
        else:
            assert r["report"] is None
        with TemporaryDirectory() as tmp:
            directory = Path(tmp)
            for path, text in case["files"].items():
                file = directory / path
                file.parent.mkdir(parents=True, exist_ok=True)
                file.write_bytes(text.encode())
            valid = bool(r["successful_commands"] and not r["unauthorized"])
            action, success, errors = (
                verify(case, r["answer"], directory) if valid else (False, False, 1)
            )
            assert errors == r["incorrect_edits"]
            assert (r["completion"] is not None) == (
                success and r["elapsed"] <= r["budget"]
            )
            assert r["elapsed"] > r["budget"] or action == (r["action"] is not None)
        export = {
            k: v
            for k, v in r.items()
            if k not in ("report", "trace", "session", "server", "answer")
        }
        rows.append(dict(**export, answer_digest=digest(r["answer"])))
    tasks = {
        k: dict(
            scope_type=c["kind"] if c["gold"] else "clean", **detection(c, reports[k])
        )
        for k, c in cases.items()
    }
    result = summarize(rows, tasks)
    out = Path(__file__).parent / "results" / "history"
    out.mkdir(exist_ok=True)
    for name, obj in [
        ("design", frozen),
        ("sessions", rows),
        ("coverage", tasks),
        ("summary", result),
    ]:
        (out / (name + ".json")).write_text(json.dumps(obj, indent=2) + "\n")
    print("MCP sessions", len({r["server"] for r in records}))
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    audit(Path(sys.argv[1]))
