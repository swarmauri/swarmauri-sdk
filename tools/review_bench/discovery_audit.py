"""Recheck proposals against pinned templates and export anonymous measurements."""

import ast
import json
import random
import statistics
import sys
import tempfile
from pathlib import Path
from time import perf_counter
from collections import Counter
from cases import contracts, REG
from discovery_cases import GOAL, generate
from discovery_trial import check_panel, digest, paired, verify


def preserved(edit, expected):
    path, old, new = edit
    if not path.endswith("/__init__.py") or expected[:2] != [path, old]:
        return False
    # No arbitrary ASTs are run. These are the only extra bindings permitted.
    public = expected[2]
    symbol = public.split()[-1]
    alias = old.split()[-1]
    variants = [
        public + "\n" + old,
        old + "\n" + public,
        public + f"\n{alias} = {symbol}",
        old + f"\n{symbol} = {alias}",
        public + f", {symbol} as {alias}",
        old + f", {symbol}",
    ]
    try:
        tree = ast.dump(ast.parse(new))
    except (SyntaxError, ValueError):
        return False
    return any(tree == ast.dump(ast.parse(v)) for v in variants)


def normalize(case, answer):
    if not isinstance(answer, list):
        return answer
    edits = []
    for edit in answer:
        if (
            isinstance(edit, list)
            and len(edit) == 3
            and all(isinstance(s, str) for s in edit)
        ):
            for expected in case["edits"]:
                if preserved(edit, expected):
                    edit = expected
                    break
        edits.append(edit)
    # Two fixes can share a line when the insertion anchors on a stale target.
    mappings = [e for e in case["edits"] if e[0] == REG]
    if len(mappings) == 2:
        missing = next(e for e in mappings if e[1] == "}")
        stale = next(e for e in mappings if e[1] != "}")
        for i, edit in enumerate(edits):
            if (
                isinstance(edit, list)
                and len(edit) == 3
                and edit[:2] == stale[:2]
                and isinstance(edit[2], str)
            ):
                if sorted(edit[2].splitlines()) == sorted(
                    [stale[2], missing[2].splitlines()[0]]
                ):
                    edits[i : i + 1] = mappings
                    break
    return edits


def registry_valid(case, answer):
    """Check the proposed insertion itself before accepting canonical order."""
    lines = case["files"][REG].splitlines()
    for file, old, new in answer:
        if file == REG:
            if lines.count(old) != 1:
                return False
            i = lines.index(old)
            lines[i : i + 1] = new.splitlines()
    try:
        tree = ast.parse("\n".join(lines))
        node = tree.body[0].value
        mapping = ast.literal_eval(node)
    except (ValueError, SyntaxError, AttributeError, IndexError):
        return False
    expected = case["files"][REG].splitlines()
    for file, old, new in case["edits"]:
        if file == REG:
            expected[expected.index(old)] = new
    target = ast.literal_eval(ast.parse("\n".join(expected)).body[0].value)
    return len(tree.body) == 1 and mapping == target and len(node.keys) == len(target)


def replay(case, answer):
    with tempfile.TemporaryDirectory() as tmp:
        base = Path(tmp)
        for file, src in case["files"].items():
            path = base / file
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(src)
        start = perf_counter()
        result = verify(case, normalize(case, answer), base)
        if result[1] and not registry_valid(case, answer):
            return result[0], False, 1, perf_counter() - start
        return *result, perf_counter() - start


def summarize(rows):
    table = {}
    for mode in ("strict", "equivalent"):
        sessions = [{**r, **r[mode]} for r in rows]
        summary = paired(sessions)
        for arm in ("control", "review"):
            group = [r for r in sessions if r["arm"] == arm]
            summary[arm].update(
                {
                    f"median_{k}": statistics.median(row[k] for row in group)
                    for k in (
                        "elapsed",
                        "commands",
                        "tokens",
                        "prep",
                        "successful_commands",
                    )
                }
            )
            summary[arm]["timeouts"] = sum(
                row["elapsed"] > row["budget"] for row in group
            )
            summary[arm]["uncached_median"] = statistics.median(
                r["tokens"] - r["cached"] for r in group
            )
        table[mode] = summary
    return table


def audit(home, out):
    specs = list(contracts())
    cases = {f"D{i:02}": generate(specs, i) for i in range(24)}
    check_panel(home, cases)
    sessions = [
        json.loads(p.read_text()) for p in sorted((home / "runs").glob("*.json"))
    ]
    assert len({r["session"] for r in sessions}) == len(sessions) == 144
    assert len({r["server"] for r in sessions}) == 1
    rows = []
    reports = {}
    rng = random.Random(83783)
    order = {}
    for rep in range(1, 4):
        ids = list(cases)
        rng.shuffle(ids)
        starts = ["review", "control"] * 12
        rng.shuffle(starts)
        order.update({(task, rep): a for task, a in zip(ids, starts)})
    for row in sessions:
        task = row["task"]
        case = cases[task]
        assert row["snapshot"] == digest(case["files"])
        assert row["prompt_digest"] == digest(GOAL)
        assert row["successful_commands"] > 0
        if row["arm"] == "review":
            assert reports.setdefault(task, row["report"]) == row["report"]
        else:
            assert row["report"] is None
        action, passed, wrong, verification = replay(case, row["answer"])
        strict = {k: row[k] for k in ("action", "completion", "incorrect_edits")}
        # Replace verification time in both arms with a fresh canonical replay.
        when = row["action"]
        assert not action or when or row["elapsed"] > row["budget"]
        finish = when + verification if passed and when else None
        equiv = dict(
            action=when,
            completion=finish if finish and finish <= row["budget"] else None,
            incorrect_edits=wrong,
        )
        public = {
            k: v
            for k, v in row.items()
            if k not in {*strict, "answer", "trace", "session", "report", "server"}
        }
        rows.append(
            dict(
                **public,
                strict=strict,
                equivalent=equiv,
                first=order[task, row["repeat"]] == row["arm"],
                verification=verification,
                report_digest=digest(row["report"]),
            )
        )
    summary = summarize(rows)
    summary["leads"] = dict(
        Counter(lead["kind"] for report in reports.values() for lead in report["leads"])
    )
    summary["defects"] = dict(
        Counter(k for case in cases.values() for k in case["kinds"])
    )
    out.mkdir(exist_ok=True)
    for name, data in [("sessions", rows), ("summary", summary)]:
        (out / (name + ".json")).write_text(json.dumps(data, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    audit(Path(sys.argv[1]), Path(__file__).parent / "results" / "discovery")
