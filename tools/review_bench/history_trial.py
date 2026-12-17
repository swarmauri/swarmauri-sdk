"""Run the frozen historical SDK integration trial. No model-supplied code executes."""

import asyncio
import hashlib
import json
import random
import subprocess
import sys
from pathlib import Path
from time import perf_counter as clock
from uuid import uuid4
from history_cases import build
from history_grade import parse, verify
from score import paired

ROOT = Path(__file__).resolve().parents[2]
HERE = Path(__file__).resolve().parent
AUTHOR = (
    ROOT
    / "plugins/swarmauri-sdk-authoring/skills/swarmauri-add-standards-standalone/SKILL.md"
)
SKILL = ROOT / "plugins/repo-review/skills/review-package/SKILL.md"
TOOLKIT = ROOT / "pkgs/60-plugins/swarmauri_toolkit_review/swarmauri_toolkit_review"
MODEL = "gpt-6.3-astra"
BUDGET = 120
SEED = 946137
RULES = """You have a scoped historical SDK checkout. Use read-only shell inspection inside the checkout only. No history, network or writes. The harness applies the semantic edits and independently verifies them. Follow the task scope over generic guidance. Output only one JSON object with string keys and string values. Use forward slashes. Return {} if no changes are needed. Never submit unchanged entries."""


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def prompt(case):
    return (
        RULES
        + "\nShared SDK authoring reference:\n"
        + AUTHOR.read_text(encoding="utf-8")
        + "\nTask:\n"
        + case["goal"]
    )


def schedule(cases):
    rng = random.Random(SEED)
    for rep in range(1, 4):
        ids = sorted(cases)
        rng.shuffle(ids)
        starts = ["control", "review"] * 12
        rng.shuffle(starts)
        for task, first in zip(ids, starts, strict=True):
            yield task, rep, first


def design(home, cases):
    labels = []
    for name in ("a", "b"):
        label = json.loads((home / f"{name}.json").read_text(encoding="utf-8-sig"))
        assert set(label) == set(cases)
        for task, c in cases.items():
            assert label[task] == c["gold"], (task, name)
        labels.append(digest(label))
    paths = [
        HERE / x
        for x in (
            "history_cases.py",
            "history_grade.py",
            "history_trial.py",
            "score.py",
            "HISTORY_PROTOCOL.md",
        )
    ] + [AUTHOR, SKILL, *sorted(TOOLKIT.glob("*.py"))]
    return dict(
        files={
            p.relative_to(ROOT).as_posix(): hashlib.sha256(
                p.read_bytes().replace(b"\r\n", b"\n")
            ).hexdigest()
            for p in paths
        },
        labels=labels,
        model=MODEL,
        budget=BUDGET,
        schedule=list(schedule(cases)),
        tasks={
            k: dict(
                kind=c["kind"],
                scope=c["scope"],
                before=c["before"],
                after=c["after"],
                count=len(c["files"]),
                edits=len(c["gold"]),
                gold=digest(c["gold"]),
                snapshot=digest(c["files"]),
                prompt=digest(prompt(c)),
            )
            for k, c in cases.items()
        },
    )


def command_failures(commands):
    """Keep diagnostic signals without persisting raw command output."""
    signals = {
        "path_missing": ("cannot find path", "no such file or directory"),
        "tool_missing": ("is not recognized as", "command not found"),
        "access_denied": ("permission denied", "access is denied"),
        "timeout": ("timed out", "timeout expired"),
        "syntax": ("parsererror", "syntax error", "regex parse error"),
    }
    for index, item in enumerate(commands):
        if item.get("exit_code") == 0:
            continue
        output = (item.get("aggregated_output") or "").strip().lower()
        signal = next(
            (name for name, terms in signals.items() if any(t in output for t in terms)),
            "unclassified" if output else "no_output",
        )
        yield dict(index=index, exit_code=item.get("exit_code"), signal=signal)


def agent(folder, request, diagnostics=None):
    from session_budget import reject_unbounded_cli

    reject_unbounded_cli()
    result = subprocess.run(
        [
            "codex",
            "exec",
            "--ephemeral",
            "--skip-git-repo-check",
            "--json",
            "--sandbox",
            "read-only",
            "-m",
            MODEL,
            "-c",
            'model_reasoning_effort="medium"',
            "-C",
            str(folder),
            "-",
        ],
        cwd=folder,
        input=request.encode(),
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        timeout=300,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    events = [json.loads(x) for x in result.stdout.splitlines()]
    usage = next((e["usage"] for e in events if e["type"] == "turn.completed"), None)
    if result.returncode or not usage:
        raise RuntimeError(
            str(events[-1:])[:300] + result.stderr.decode(errors="replace")[-200:]
        )
    items = [e["item"] for e in events if e["type"] == "item.completed"]
    messages = [x["text"] for x in items if x["type"] == "agent_message"]
    commands = [x for x in items if x["type"] == "command_execution"]
    if diagnostics is not None:
        diagnostics.extend(command_failures(commands))
    return (
        parse(messages[-1] if messages else ""),
        usage,
        events[0]["thread_id"],
        [(x["command"], x.get("exit_code")) for x in commands],
    )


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

        async def scan(folder, public):
            response = await client.call_tool(
                "review_scope",
                {"request": {"discover": folder.name, "require_public": public}},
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
                report = await scan(folder, case["kind"] == "facade")
                request += (
                    "\nReview discovery already ran. Its advisory findings may be incomplete. No additional MCP access.\n"
                    + SKILL.read_text(encoding="utf-8")
                    + "\n"
                    + json.dumps(report)
                    + "\n"
                    + RULES
                )
            prep = clock() - begin
            answer, usage, thread, trace = await asyncio.to_thread(
                agent, folder, request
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
