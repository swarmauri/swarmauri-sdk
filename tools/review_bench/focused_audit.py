"""Replay the fixed rubric, redact private traces and calculate acceptance gates."""

import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

from focused_cases import OLD_REG as REG
from focused_cases import build
from history_grade import mapping
from focused_grade import verify
from focused_trial import design, digest
import ast
from history_audit import summarize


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
        if (
            case["kind"] == "sources"
            and lead["kind"] == "dependency_source"
            and lead["path"] == case["scope"]
            and gold.get(lead["dependency"]) == lead["expected"]
        ):
            key = lead["dependency"]
        if key is not None:
            matched.add(key)
            first = first or i
    return dict(
        route=report["route"],
        brief=bool(report.get("brief")),
        required=len(gold),
        reported=len(report["leads"]),
        matched=len(matched),
        first_match=first,
        omitted=report["omitted"],
        unparsed=report["unparsed_count"],
    )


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
    out = Path(__file__).parent / "results" / "focused"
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
