"""Prospective diagnostic only. Never pool this with the acceptance trial."""

import asyncio
import json
import random
import sys
from pathlib import Path
from statistics import median
from time import perf_counter
from uuid import uuid4
from search_cases import build
from focused_grade import verify as verify_focused
from integration_grade import verify as verify_dependency
from history_trial import BUDGET, ROOT, agent, prompt, digest
from mcp import ClientSession, StdioServerParameters
from mcp.client.stdio import stdio_client

GUIDE = ROOT / "plugins/repo-review/references/single-search.md"


def plan(cases):
    rng = random.Random(80471)
    for repeat in range(1, 4):
        ids = sorted(cases)
        first = ["control", "review"] * 3
        rng.shuffle(ids)
        rng.shuffle(first)
        for task, arm in zip(ids, first, strict=True):
            yield task, repeat, arm


def freeze(home, cases):
    for f in ["a", "b"]:
        assert json.loads((home / (f + ".json")).read_text(encoding="utf-8-sig")) == {
            t: v["gold"] for t, v in cases.items()
        }
    return dict(
        schedule=list(plan(cases)),
        cases=digest(cases),
        prompts=digest([prompt(c) for c in cases.values()]),
        guide=digest(GUIDE.read_text()),
        runner=digest(Path(__file__).read_text()),
        budget=BUDGET,
    )


def summarize(rows):
    groups = {x["task"] for x in rows}
    assert len(groups) == 6 and len(rows) == 36
    assert len(set((x["task"], x["repeat"], x["arm"]) for x in rows)) == 36
    result = {}
    for field in ("action", "completion", "tokens", "commands"):

        def value(task, arm):
            return median(
                x[field] if x[field] is not None else BUDGET
                for x in rows
                if x["arm"] == arm and x["task"] == task
            )

        result[field] = median(
            1 - value(t, "review") / value(t, "control") for t in groups
        )
    for arm in ("control", "review"):
        g = [x for x in rows if x["arm"] == arm]
        result[arm] = dict(
            passed=sum(x["completion"] is not None for x in g),
            failures=sum(x["commands"] - x["ok"] for x in g),
            median_commands=median(x["commands"] for x in g),
            median_elapsed=median(x["elapsed"] for x in g),
        )
    return result


async def main(home):
    cases = build()
    data = freeze(home, cases)
    path = home / "protocol.json"
    if sys.argv[2] == "freeze":
        with path.open("x") as file:
            json.dump(data, file, indent=2)
        print(digest(data))
        return
    assert sys.argv[2] == "run" and digest(json.loads(path.read_text())) == digest(data)
    work = home / "work"
    work.mkdir(exist_ok=True)
    slots = asyncio.Semaphore(3)
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "swarmauri_toolkit_review.mcp_server"],
        cwd=work,
    )
    async with stdio_client(params) as streams, ClientSession(*streams) as client:
        await client.initialize()

        async def one(task, rep, arm):
            file = home / f"{task}-{rep}-{arm}.json"
            if file.exists():
                return
            folder = work / uuid4().hex
            case = cases[task]
            for k, text in case["files"].items():
                p = folder / k
                p.parent.mkdir(exist_ok=True, parents=True)
                p.write_bytes(text.encode())
            request = prompt(case)
            start = perf_counter()
            if arm == "review":
                opts = {
                    "facade": {"require_public": True},
                    "imports": {"focus": "migration", "symbol": case["scope"]},
                    "sources": {
                        "focus": "dependencies",
                        "standalone": True,
                        "consumer": case["scope"],
                    },
                }[case["kind"]]
                reply = await client.call_tool(
                    "review_scope",
                    {"request": dict(discover=folder.name, brief=True, **opts)},
                )
                assert not reply.isError
                brief = reply.structuredContent["brief"]
                if brief:
                    request += (
                        "\n"
                        + GUIDE.read_text()
                        + "\n"
                        + json.dumps(brief, separators=(",", ":"))
                        + "\nReturn only the requested JSON object."
                    )
            answer, usage, thread, trace = await asyncio.to_thread(
                agent, folder, request
            )
            elapsed = perf_counter() - start
            actual = {
                p.relative_to(folder).as_posix(): p.read_bytes().decode()
                for p in folder.rglob("*")
                if p.is_file()
            }
            ok = sum(rc == 0 for _, rc in trace)
            verify = verify_dependency if case["kind"] == "sources" else verify_focused
            action, success, errors = (
                verify(case, answer, folder)
                if ok and actual == case["files"]
                else (False, False, 1)
            )
            end = perf_counter() - start
            row = dict(
                task=task,
                repeat=rep,
                arm=arm,
                commands=len(trace),
                ok=ok,
                action=elapsed if action and elapsed <= BUDGET else None,
                completion=end if success and end <= BUDGET else None,
                elapsed=end,
                incorrect=errors,
                tokens=usage["input_tokens"] + usage["output_tokens"],
            )
            file.write_text(json.dumps(row))
            print(file.stem, round(end, 2), ok, success, flush=True)

        async def pair(t, r, a):
            async with slots:
                await one(t, r, a)
                await one(t, r, "control" if a == "review" else "review")

        for rep in range(1, 4):
            await asyncio.gather(*(pair(*row) for row in plan(cases) if row[1] == rep))
    rows = [json.loads(p.read_text()) for p in sorted(home.glob("S*-*-*.json"))]
    summary = summarize(rows)
    (Path(__file__).parent / "results" / "search_pilot.json").write_text(
        json.dumps(dict(protocol=data, rows=rows, summary=summary), indent=2) + "\n"
    )
    print(summary)


if __name__ == "__main__":
    asyncio.run(main(Path(sys.argv[1])))
