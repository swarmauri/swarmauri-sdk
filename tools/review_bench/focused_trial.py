"""Run the prospectively frozen coverage-routed trial."""

import asyncio
import hashlib
import json
from pathlib import Path
import sys
from time import perf_counter as clock
from uuid import uuid4
from focused_cases import build
from focused_grade import verify
from history_trial import (
    design as original_design,
    agent,
    schedule,
    prompt,
    digest,
    HERE,
    ROOT,
    MODEL,
    BUDGET,
)
from score import paired


GUIDE = ROOT / "plugins/repo-review/references/verify-brief.md"


def design(home, cases):
    data = original_design(home, cases)
    for name in (
        "focused_cases.py",
        "focused_trial.py",
        "focused_grade.py",
        "focused_audit.py",
        "FOCUSED_PROTOCOL.md",
        "integration_cases.py",
        "integration_grade.py",
        "integration_trial.py",
        "integration_audit.py",
        "history_audit.py",
        "cases.py",
        "INTEGRATION_PROTOCOL.md",
    ):
        p = HERE / name
        data["files"][p.relative_to(ROOT).as_posix()] = hashlib.sha256(
            p.read_bytes().replace(b"\r\n", b"\n")
        ).hexdigest()
    data["files"][GUIDE.relative_to(ROOT).as_posix()] = hashlib.sha256(
        GUIDE.read_bytes().replace(b"\r\n", b"\n")
    ).hexdigest()
    return data


def options(case):
    if case["kind"] == "facade":
        return {"require_public": True}
    if case["kind"] == "sources":
        return {
            "focus": "dependencies",
            "consumer": case["scope"],
            "standalone": True,
            "editable": case["editable"],
        }
    return {"focus": "migration", "symbol": case["scope"]}


async def run(home, cases, fingerprint):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    work = home / "work"
    runs = home / "runs"
    for d in (work, runs):
        d.mkdir(exist_ok=True)
    params = StdioServerParameters(
        command=sys.executable,
        args=["-m", "swarmauri_toolkit_review.mcp_server"],
        cwd=work,
    )
    start = clock()
    async with stdio_client(params) as streams, ClientSession(*streams) as client:
        await client.initialize()
        startup = clock() - start
        server = uuid4().hex

        async def scan(folder, case):
            response = await client.call_tool(
                "review_scope",
                {"request": {"discover": folder.name, "brief": True, **options(case)}},
            )
            if response.isError:
                raise RuntimeError(response.content)
            return response.structuredContent

        print("initialized", startup, flush=True)

        async def one(task, rep, arm):
            record = runs / f"{task}-{rep}-{arm}.json"
            if record.exists():
                if json.loads(record.read_text())["design"] != fingerprint:
                    raise ValueError("Trial drift")
                return
            folder = work / uuid4().hex
            case = cases[task]
            for file, src in case["files"].items():
                path = folder / file
                path.parent.mkdir(exist_ok=True, parents=True)
                path.write_bytes(src.encode())
            base = prompt(case)
            begin = clock()
            request = base
            report = None
            if arm == "review":
                report = await scan(folder, case)
                if report.get("brief"):
                    request += (
                        "\nReview discovery complete. No further MCP access. "
                        "Verify with a successful targeted read-only shell command. "
                        + GUIDE.read_text(encoding="utf-8")
                        + "\n"
                        + json.dumps(report["brief"], separators=(",", ":"))
                        + "\nReturn only the requested JSON object."
                    )
            prep = clock() - begin
            diagnostics = []
            answer, usage, thread, trace = await asyncio.to_thread(
                agent, folder, request, diagnostics
            )
            elapsed = clock() - begin
            actual = {
                p.relative_to(folder).as_posix(): p.read_bytes().decode()
                for p in folder.rglob("*")
                if p.is_file()
            }
            unauthorized = int(actual != case["files"])
            ok = sum(code == 0 for _, code in trace)
            action, success, wrong = (
                verify(case, answer, folder)
                if ok and not unauthorized
                else (False, False, 1)
            )
            finish = clock() - begin
            row = dict(
                task=task,
                arm=arm,
                repeat=rep,
                design=fingerprint,
                budget=BUDGET,
                snapshot=digest(case["files"]),
                prompt_digest=digest(base),
                model=MODEL,
                permissions="read-only",
                action=elapsed if action and elapsed <= BUDGET else None,
                completion=finish if success and finish <= BUDGET else None,
                elapsed=finish,
                prep=prep,
                commands=len(trace),
                successful_commands=ok,
                tokens=usage["input_tokens"] + usage["output_tokens"],
                cached=usage.get("cached_input_tokens", 0),
                incorrect_edits=wrong,
                unauthorized=unauthorized,
                answer=answer,
                report=report,
                session=thread,
                trace=trace,
                command_failures=diagnostics,
                server=server,
                startup=startup,
            )
            record.write_text(json.dumps(row))
            print(record.stem, round(finish, 2), ok, success, flush=True)

        slots = asyncio.Semaphore(3)

        async def pair(task, rep, first):
            async with slots:
                for arm in first, ("review" if first == "control" else "control"):
                    await one(task, rep, arm)

        for rep in range(1, 4):
            await asyncio.gather(
                *(pair(t, r, a) for t, r, a in schedule(cases) if r == rep)
            )
    print(paired([json.loads(p.read_text()) for p in runs.glob("*.json")]))


if __name__ == "__main__":
    home = Path(sys.argv[1]).resolve()
    cases = build()
    assert cases == json.loads((home / "cases.json").read_text())
    data = design(home, cases)
    frozen = home / "freeze.json"
    if sys.argv[2] == "freeze":
        with frozen.open("x") as out:
            json.dump(data, out, indent=2)
        print(digest(data))
    elif sys.argv[2] == "run" and digest(data) == digest(
        json.loads(frozen.read_text())
    ):
        asyncio.run(run(home, cases, digest(data)))
    else:
        raise ValueError("Unfrozen or mismatched inputs")
