"""Untimed missing-data and work reviews plus a rules-only comparison."""

from concurrent.futures import ThreadPoolExecutor
import json
import subprocess
from trial import HOME, SKILLS, CLI, cases, setup


def challenge(case):
    from session_budget import reject_unbounded_cli

    reject_unbounded_cli()
    ident = case["id"]
    folder = HOME / "extra" / ident
    if folder.exists():
        raise FileExistsError(folder)
    setup({"files": case.get("files", {})}, folder)
    data = ident.startswith("D")
    if data:
        operation = "review_missingness"
        request = {
            "kind": "data",
            "inputs": {
                "fields": case["fields"],
                "data": case["rows"],
                "baseline": case["baseline"],
            },
        }
        skill = "evaluate-missingness"
        instruction = "List only field names with an increased missing rate. Zero is present. Only omitted or null fields count as missing."
    else:
        operation = "review_work"
        request = {"requirements": case["requirements"], "supplied": case["supplied"]}
        skill = "review-agent-work"
        instruction = "List requirement names that lack a supplied, existing matching log showing explicit exit 0. Skips, absent logs and failures are insufficient."

    def query(payload):
        raw = subprocess.run(
            [str(CLI), operation, "--root", str(folder)],
            input=json.dumps(payload),
            text=True,
            capture_output=True,
            timeout=30,
            check=True,
        )
        return json.loads(raw.stdout)

    report = query(request)
    guidance = (SKILLS / skill / "SKILL.md").read_text(encoding="utf-8")
    prompt = (
        "Apply this review guidance to a complete, self-contained case. The requested tool was already executed. Use no other tools.\n"
        + guidance
        + "\nTask: "
        + instruction
        + "\nInputs: "
        + json.dumps(case)
        + "\nTool report: "
        + json.dumps(report)
        + "\nRespond ONLY with a JSON array of field or requirement names in descending priority. Use [] for no issues."
    )
    result = subprocess.run(
        [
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
        ],
        input=prompt.encode(),
        stdout=subprocess.PIPE,
        stderr=subprocess.DEVNULL,
        cwd=folder,
        timeout=90,
        check=True,
    )
    events = [
        json.loads(line) for line in result.stdout.splitlines() if line.startswith(b"{")
    ]
    reply = [
        e["item"]["text"]
        for e in events
        if e["type"] == "item.completed" and e["item"]["type"] == "agent_message"
    ][-1]
    row = {
        "id": ident,
        "answer": json.loads(reply),
        "report": report,
        "usage": events[-1]["usage"],
    }
    if data:
        field_scores = {}
        for key in case["fields"]:
            single = query(
                {
                    "kind": "data",
                    "inputs": {
                        "fields": [key],
                        "data": case["rows"],
                        "baseline": {key: case["baseline"][key]},
                    },
                }
            )["report"]
            field_scores[key] = {
                "delta": single["rates"][key] - case["baseline"][key],
                "js": single["js_divergence_nats"],
                "distance": single["euclidean_distance"],
            }
        regression = [key for key in field_scores if field_scores[key]["delta"] > 0]
        row["rules"] = sorted(regression, key=lambda k: -field_scores[k]["delta"])
        row["metric_divergence"] = sorted(
            regression,
            key=lambda k: -(field_scores[k]["distance"] + field_scores[k]["js"]),
        )
        row["scores"] = field_scores
    (HOME / "extra" / (ident + ".json")).write_text(json.dumps(row), encoding="utf-8")
    print(ident, row["answer"], flush=True)


if __name__ == "__main__":
    with ThreadPoolExecutor(3) as pool:
        list(
            pool.map(challenge, [v for k, v in cases.items() if not k.startswith("T")])
        )
