"""Paired, read-only Codex patch proposals with external bounded application."""

import concurrent.futures as cf
import hashlib
import json
import random
import subprocess
import sys
import time
from pathlib import Path

from cases import REG

ROOT = Path(__file__).resolve().parents[2]
HOME = Path(sys.argv[1]).resolve()
BUDGET = 90
SEED = 172901
CLI = ROOT / "pkgs/.uv-cache/review-env/Scripts/swarmauri-review.exe"
SKILLS = ROOT / "plugins/repo-review/skills"
AUTHOR = (
    ROOT
    / "plugins/swarmauri-sdk-authoring/skills/swarmauri-add-standards-standalone/SKILL.md"
)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read(name):
    return json.loads((HOME / name).read_text(encoding="utf-8-sig"))


def stable(x):
    return json.dumps(x, sort_keys=True).encode()


cases = {c["id"]: c for c in read("cases.json")}
labels = read("labels_a.json")
if labels != read("labels_b.json") or set(labels) != set(cases):
    raise ValueError("Reviewers must agree on all cases")


def fields(case):
    key, target = next(iter(case["public"].items()))
    sym = target.split(":")[1]
    return {
        "entry": target,
        "registry": target.replace(":", "."),
        "index": case["package"],
        "member": case["package"][5:],
        "source": True,
        "export": sym,
        "client": sym,
        "test": key,
    }


def lines(case):
    pkg = case["package"]
    name = pkg.split("/")[-1]
    return {
        "entry": (pkg + "/pyproject.toml", 4),
        "registry": (REG, 2),
        "index": ("index.toml", 2),
        "member": ("pkgs/pyproject.toml", 1),
        "source": ("pkgs/pyproject.toml", 3),
        "export": (pkg + "/" + name + "/__init__.py", 0),
        "client": ("consumer.py", 0),
        "test": (pkg + "/tests/test_registration.py", 3),
    }


def solve(case, folder, answer):
    expected = fields(case)
    observed = case["values"]
    gold = {k: v for k, v in expected.items() if v != observed[k]}
    assert sorted(gold) == labels[case["id"]]
    correct = []
    for key, value in answer.items():
        if key in gold and type(value) is type(gold[key]) and value == gold[key]:
            correct.append(key)
    # Never execute returned code. Only literal substitutions into isolated inputs.
    for k in correct:
        file, index = lines(case)[k]
        path = folder / file
        rows = path.read_text(encoding="utf-8").splitlines()

        def literal(value):
            return value if isinstance(value, str) else json.dumps(value)

        old = literal(observed[k])
        assert old in rows[index]
        rows[index] = rows[index].replace(old, literal(answer[k]), 1)
        path.write_text("\n".join(rows), encoding="utf-8")
    for k, (file, index) in lines(case).items():
        row = (folder / file).read_text(encoding="utf-8").splitlines()[index]
        if k in correct:
            assert str(expected[k] if k != "source" else "true") in row
    return (
        bool(correct) or (not gold and not answer),
        len(correct) == len(gold) == len(answer),
        len(answer) - len(correct),
        correct,
    )


def prompt(case):
    return (
        "Self-contained patch task. Use only supplied context. No tools or commentary. Our harness applies literal field edits to the files and independently verifies them. "
        "Fix every mismatch to the authoritative package and public contract below. The provided files are a reduced projection. Scope only these eight values. "
        "entry is the declared module:class target, registry is dotted target, member is workspace path relative to pkgs, source is boolean workspace=true, index is repository-relative package path, export and client are imported class names, test is the full public registry key tested. "
        "Return ONLY a flat JSON object of changed field keys and their correct new scalar values, in priority order. Return {} if clean. Do not include unchanged fields. "
        "No edits outside the eight fields. Do not assess runtime or missing test reports.\n"
        + json.dumps(
            {k: case[k] for k in ("package", "public", "files")}, sort_keys=True
        )
    )


def setup(case, folder):
    folder.mkdir(parents=True)
    for file, body in case["files"].items():
        path = folder / file
        path.parent.mkdir(exist_ok=True, parents=True)
        path.write_text(body, encoding="utf-8")


def review(case, folder):
    req = {"package": case["package"], "public": case["public"], "require_tests": False}
    output = subprocess.run(
        [str(CLI), "review_package", "--root", str(folder)],
        input=json.dumps(req),
        capture_output=True,
        text=True,
        check=True,
        timeout=30,
    )
    report = json.loads(output.stdout)
    findings = [
        {
            "check": r["criterion"]["id"],
            "expected": r["criterion"]["expected"],
            "observed": r["observation"]["value"],
            "reason": r["reason"],
        }
        for r in report["children"]
        if r["finding"]
    ]
    return (
        "\nAdditional context supplied by Swarmauri Review. Its static package report is partial and does not check consumer imports or test assertions. Treat findings as leads, not authoritative.\n"
        + (SKILLS / "review-package/SKILL.md").read_text(encoding="utf-8")
        + "\n"
        + json.dumps(findings)
    ), findings


def plan():
    rng = random.Random(SEED)
    schedule = []
    for rep in (1, 2, 3):
        ids = sorted(k for k in cases if k.startswith("T"))
        rng.shuffle(ids)
        starts = ["review", "control"] * 12
        rng.shuffle(starts)
        for id_, first in zip(ids, starts):
            schedule.append((id_, rep, first))
    return schedule


def run(id_, rep, arm):
    from session_budget import reject_unbounded_cli

    reject_unbounded_cli()
    case = cases[id_]
    name = f"{id_}-{rep}-{arm}"
    record = HOME / "runs" / (name + ".json")
    if record.exists():
        return
    folder = HOME / "work" / name
    setup(case, folder)
    task = prompt(case)
    standard = (
        "\nShared SDK authoring reference (only use applicable scope):\n"
        + AUTHOR.read_text(encoding="utf-8")
    )
    start = time.perf_counter()
    report = []
    extra = ""
    if arm == "review":
        extra, report = review(case, folder)
    prep = time.perf_counter() - start
    command = [
        "codex",
        "exec",
        "--ephemeral",
        "--skip-git-repo-check",
        "--json",
        "--sandbox",
        "read-only",
        "-C",
        str(folder),
        "-",
    ]
    result = subprocess.run(
        command,
        input=(standard + extra + "\n" + task).encode(),
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        cwd=folder,
        timeout=BUDGET - prep,
        creationflags=getattr(subprocess, "CREATE_NO_WINDOW", 0),
    )
    elapsed = time.perf_counter() - start
    events = [json.loads(x) for x in result.stdout.splitlines() if x.startswith(b"{")]
    usage = next((x["usage"] for x in events if x["type"] == "turn.completed"), None)
    if result.returncode or not usage:
        raise RuntimeError((name, str(events[-1:])[:250]))
    messages = [
        x["item"]["text"]
        for x in events
        if x["type"] == "item.completed" and x["item"]["type"] == "agent_message"
    ]
    response = messages[-1].strip() if messages else ""
    try:
        answer = json.loads(response.removeprefix("```json").removesuffix("```"))
        if not isinstance(answer, dict):
            raise ValueError()
    except ValueError:
        answer = {"parse_error": None}
    action, completed, incorrect, correct = solve(case, folder, answer)
    finish = time.perf_counter() - start
    row = dict(
        task=id_,
        repeat=rep,
        arm=arm,
        snapshot=sha(stable(case)),
        prompt_digest=sha((standard + task).encode()),
        model="gpt-6.3-astra",
        permissions="read-only",
        budget=BUDGET,
        action=elapsed if action and elapsed <= BUDGET else None,
        completion=finish if completed and finish <= BUDGET else None,
        elapsed=finish,
        prep=prep,
        tokens=usage["input_tokens"] + usage["output_tokens"],
        cached=usage.get("cached_input_tokens", 0),
        incorrect_edits=incorrect,
        unauthorized=0,
        answer=answer,
        correct=correct,
        findings=report,
        session=events[0].get("thread_id"),
    )
    record.write_bytes(stable(row))
    print(name, round(finish, 2), completed, flush=True)


def pair(job):
    id_, rep, first = job
    for arm in [first, "review" if first == "control" else "control"]:
        run(id_, rep, arm)


if __name__ == "__main__":
    for c in cases.values():
        if c["id"].startswith("T"):
            assert (
                sorted(k for k, v in fields(c).items() if v != c["values"][k])
                == labels[c["id"]]
            )
    schedule = plan()
    lock = {
        "cases": sha(stable(cases)),
        "labels": sha(stable(labels)),
        "schedule": schedule,
        "budget": BUDGET,
        "runner": sha(Path(__file__).read_bytes()),
        "author": sha(AUTHOR.read_bytes()),
        "review": sha((SKILLS / "review-package/SKILL.md").read_bytes()),
    }
    frozen = HOME / "frozen.json"
    if not frozen.exists():
        frozen.write_bytes(stable(lock))
    assert frozen.read_bytes() == stable(lock)
    (HOME / "runs").mkdir(exist_ok=True)
    if len(sys.argv) > 2 and sys.argv[2] == "freeze":
        print(sha(frozen.read_bytes()))
    else:
        with cf.ThreadPoolExecutor(3) as executor:
            for i in range(0, len(schedule), 3):
                list(executor.map(pair, schedule[i : i + 3]))
