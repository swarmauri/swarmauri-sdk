"""Score complete randomized triples with failures retained."""

from collections import Counter
import json
from pathlib import Path
from random import Random
from statistics import median
import sys


def reductions(values):
    rng = Random(20261217)
    boot = sorted(median(rng.choices(values, k=len(values))) for _ in range(10000))
    return dict(median=median(values), interval=[boot[249], boot[9749]])


def score(home):
    from live_cases import digest

    design = json.loads((home / "frozen.json").read_text())
    cases = json.loads((home / "cases.json").read_text())
    assert design["cases"] == digest(cases)
    rows = [json.loads(p.read_text()) for p in (home / "runs").glob("*.json")]
    assert len(rows) == len({r["thread"] for r in rows}) == 270
    assert all(r["design"] == digest(design) for r in rows)
    arms = ["plain", "evidence", "quality"]
    details = {}
    summary = {}
    for arm in arms:
        group = [r for r in rows if r["arm"] == arm]
        summary[arm] = dict(
            success=sum(r["completion"] is not None for r in group),
            wrong=sum(r["wrong"] for r in group),
            unauthorized=sum(r["unauthorized"] for r in group),
            commands=sum(r["commands"] for r in group),
            failures=sum(len(r["failures"]) for r in group),
            clean_failures=sum(
                not cases[r["task"]]["gold"] and r["completion"] is None for r in group
            ),
            signals=dict(Counter(f["signal"] for r in group for f in r["failures"])),
        )
        for k, c in cases.items():
            samples = [r for r in group if r["task"] == k]
            assert len(samples) == 3 and {r["rep"] for r in samples} == {0, 1, 2}
            task = details.setdefault(k, dict(repo=c["repo"], clean=not c["gold"]))
            task[arm] = {
                f: median(
                    r[f] if r[f] is not None else design["budget"] for r in samples
                )
                for f in ("action", "completion", "tokens", "prep")
            }
        summary[arm]["times"] = {
            f: median(t[arm][f] for t in details.values())
            for f in ("action", "completion", "tokens", "prep")
        }
    micro = json.loads((home / "micro.json").read_text())
    hits = sum(r["quality"]["hits"] for r in micro["cases"].values())
    props = sum(r["quality"]["proposals"] for r in micro["cases"].values())
    detect = dict(
        precision=hits / props if props else 0,
        recall=hits / sum(len(c["gold"]) for c in cases.values()),
        useful=sum(r["quality"]["top"] for r in micro["cases"].values()) / 24,
    )
    comparisons = {}
    for left, right in [
        ("plain", "quality"),
        ("evidence", "quality"),
        ("plain", "evidence"),
    ]:

        def compare(f, subset):
            return reductions(
                [1 - t[right][f] / t[left][f] for t in details.values() if subset(t)]
            )

        stats = {
            f: compare(f, lambda t: True) for f in ("action", "completion", "tokens")
        }
        stats["clean"] = compare("completion", lambda t: t["clean"])
        stats["defects"] = compare("completion", lambda t: not t["clean"])
        stats["repos"] = {
            repo: compare("completion", lambda t: t["repo"] == repo)["median"]
            for repo in sorted({t["repo"] for t in details.values()})
        }
        a, b = summary[left], summary[right]
        gates = {
            f: stats[f]["median"] >= limit and stats[f]["interval"][0] > 0
            for f, limit in (("action", 0.20), ("completion", 0.15))
        }
        gates.update(
            accuracy=b["success"] >= a["success"],
            safety=b["wrong"] <= a["wrong"]
            and not (a["unauthorized"] or b["unauthorized"]),
            clean=b["clean_failures"] == 0,
            tokens=stats["tokens"]["median"] >= -0.15,
        )
        if right == "quality":
            gates.update(
                precision=detect["precision"] >= 0.95,
                recall=detect["recall"] >= 0.90,
                useful=detect["useful"] >= 0.85,
            )
        stats["gates"] = gates
        stats["strict"] = (
            all(gates.values())
            and stats["action"]["median"] >= 0.30
            and stats["completion"]["median"] >= 0.30
            and stats["clean"]["median"] >= 0.20
            and not (b["failures"] or b["wrong"])
        )
        comparisons[right + "_vs_" + left] = stats
    for arm in arms[1:]:
        times = sorted(
            v[arm]["seconds"][i] for v in micro["cases"].values() for i in range(1, 6)
        )
        summary[arm]["warm_ms"] = [median(times) * 1000, times[142] * 1000]
    return dict(
        summary=summary, comparisons=comparisons, detection=detect, tasks=details
    )


if __name__ == "__main__":
    home = Path(sys.argv[1])
    result = score(home)
    (home / "summary.json").write_text(json.dumps(result, indent=2))
    print(json.dumps(result["summary"]))
