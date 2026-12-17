"""Run fresh read-only agents against isolated workspaces with one MCP session."""

import asyncio
import hashlib
import json
import random
import subprocess
import sys
import time
from pathlib import Path
from uuid import uuid4
from discovery_cases import GOAL, generate
from cases import contracts
from score import paired

ROOT = Path(__file__).resolve().parents[2]
SKILL = ROOT / "plugins/repo-review/skills/review-package/SKILL.md"
MODEL = "gpt-6.3-astra"
BUDGET = 120
clock = time.perf_counter


def digest(obj):
    return hashlib.sha256(json.dumps(obj, sort_keys=True).encode()).hexdigest()


def check_panel(home, cases):
    for n in (1, 2):
        panel = json.loads((home / f"panel{n}.json").read_text(encoding="utf-8-sig"))
        assert set(panel) == set(cases)
        for task, case in cases.items():
            assert sorted(panel[task]) == sorted(e[0] for e in case["edits"]), (
                task,
                n,
                panel[task],
                case["edits"],
            )


def verify(case, answer, folder):
    gold = case["edits"].copy()
    incorrect = 0
    correct = 0
    if not isinstance(answer, list):
        return False, False, 1
    for edit in answer:
        if (
            not isinstance(edit, list)
            or len(edit) != 3
            or not all(isinstance(s, str) for s in edit)
        ):
            incorrect += 1
            continue
        file, old, new = edit
        match = None
        for expected in gold:
            if file != expected[0]:
                continue
            if edit == expected or (
                expected[1] == "}"
                and old in case["files"][file].splitlines()
                and old.strip()
                and new.splitlines()
                in (
                    [old, expected[2].splitlines()[0]],
                    [expected[2].splitlines()[0], old],
                )
            ):
                match = expected
                break
        if match is None:
            incorrect += 1
            continue
        gold.remove(match)
        # Apply only trusted canonical edits, normalizing dictionary insertion order.
        path = folder / file
        rows = path.read_text().split("\n")
        rows[rows.index(match[1])] = match[2]
        path.write_text("\n".join(rows))
        correct += 1
    passed = not incorrect and not gold
    if passed:
        # Only exact template-derived source is eligible to run.
        actual = {
            p.relative_to(folder).as_posix() for p in folder.rglob("*") if p.is_file()
        }
        if actual != set(case["files"]):
            raise ValueError("Unexpected workspace content")
        for file, src in case["files"].items():
            rows = src.split("\n")
            for path, old, new in case["edits"]:
                if file == path:
                    rows[rows.index(old)] = new
            assert (folder / file).read_text() == "\n".join(rows)
        subprocess.run(
            [
                sys.executable,
                "-I",
                "-S",
                "-B",
                str(Path(__file__).with_name("verify_workspace.py")),
                str(folder),
            ],
            check=True,
            timeout=10,
        )
    return bool(correct) or passed, passed, incorrect


def agent(folder, prompt):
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
            "-C",
            str(folder),
            "-",
        ],
        cwd=folder,
        input=prompt.encode(),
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
    try:
        answer = json.loads(
            messages[-1]
            .strip()
            .removeprefix("\x60\x60\x60json")
            .removesuffix("\x60\x60\x60")
        )
    except (ValueError, IndexError):
        answer = None
    commands = [x for x in items if x["type"] == "command_execution"]
    return (
        answer,
        usage,
        len(commands),
        sum(x.get("exit_code") == 0 for x in commands),
        events[0]["thread_id"],
        [x["command"] for x in commands],
    )


async def main(home):
    from mcp import ClientSession, StdioServerParameters
    from mcp.client.stdio import stdio_client

    specs = list(contracts())
    cases = {f"D{i:02}": generate(specs, i) for i in range(24)}
    if cases != json.loads((home / "cases.json").read_text()):
        raise ValueError("Only pinned, generated cases are accepted")
    check_panel(home, cases)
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
        session = uuid4().hex

        async def scan(folder):
            response = await client.call_tool(
                "review_scope", {"request": {"discover": folder.name}}
            )
            if response.isError:
                raise RuntimeError(response.content)
            return response.structuredContent

        probe = work / session
        probe.mkdir()
        assert (await scan(probe))["files"] == 0
        (probe / "example.py").write_text("pass")
        assert (await scan(probe))["files"] == 1
        print("warm", startup, flush=True)

        async def run(task, rep, arm):
            record = runs / f"{task}-{rep}-{arm}.json"
            if record.exists():
                return
            folder = work / uuid4().hex
            case = cases[task]
            for file, src in case["files"].items():
                p = folder / file
                p.parent.mkdir(exist_ok=True, parents=True)
                p.write_text(src)
            begin = clock()
            prompt = GOAL
            report = None
            if arm == "review":
                report = await scan(folder)
                prompt += (
                    "\nSwarmauri Review already ran discovery. Follow applicable guidance only. No further MCP access.\n"
                    + SKILL.read_text()
                    + "\n"
                    + json.dumps(report)
                )
            prep = clock() - begin
            answer, usage, count, ok, thread, commands = await asyncio.to_thread(
                agent, folder, prompt
            )
            elapsed = clock() - begin
            assert all((folder / f).read_text() == v for f, v in case["files"].items())
            action, success, wrong = await asyncio.to_thread(
                verify, case, answer, folder
            )
            finish = clock() - begin
            row = dict(
                task=task,
                arm=arm,
                repeat=rep,
                budget=BUDGET,
                snapshot=digest(case["files"]),
                prompt_digest=digest(GOAL),
                model=MODEL,
                permissions="read-only",
                action=elapsed if action and elapsed <= BUDGET else None,
                completion=finish if success and finish <= BUDGET else None,
                elapsed=finish,
                prep=prep,
                commands=count,
                successful_commands=ok,
                tokens=usage["input_tokens"] + usage["output_tokens"],
                cached=usage.get("cached_input_tokens", 0),
                incorrect_edits=wrong,
                unauthorized=0,
                answer=answer,
                report=report,
                session=thread,
                trace=commands,
                server=session,
                startup=startup,
            )
            record.write_text(json.dumps(row))
            print(record.stem, round(finish, 2), count, success, flush=True)

        rng = random.Random(83783)
        slots = asyncio.Semaphore(3)

        async def pair(task, rep, first):
            async with slots:
                for arm in first, ("review" if first == "control" else "control"):
                    await run(task, rep, arm)

        for rep in range(1, 4):
            ids = list(cases)
            rng.shuffle(ids)
            starts = ["review", "control"] * 12
            rng.shuffle(starts)
            await asyncio.gather(*(pair(t, rep, a) for t, a in zip(ids, starts)))
    print(paired([json.loads(p.read_text()) for p in runs.glob("*.json")]))


if __name__ == "__main__":
    asyncio.run(main(Path(sys.argv[1]).resolve()))
