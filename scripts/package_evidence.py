"""Reuse only successful package jobs from this trusted PR and base."""

import hashlib
import json
import os
import subprocess
import tomllib
from collections import defaultdict
from pathlib import Path
from time import monotonic
from urllib.parse import urlencode
from urllib.request import Request, urlopen


def digest(value):
    return hashlib.sha256(json.dumps(value, sort_keys=True).encode()).hexdigest()


def fingerprints(lock, tree, base):
    """Bind each test to its Git inputs and all reachable uv resolution variants."""
    members = {}
    records = defaultdict(list)
    edges = defaultdict(set)
    for item in lock["package"]:
        source = item["source"]
        name = item["name"]
        if "editable" in source:
            members[source["editable"]] = name
        elif not (
            "registry" in source or "git" in source or source == {"virtual": "."}
        ):
            raise ValueError("unrecognized package source")
        records[name].append(digest(item))
        deps = list(item.get("dependencies", []))
        for group in ("optional-dependencies", "dev-dependencies"):
            for dependencies in item.get(group, {}).values():
                deps.extend(dependencies)
        edges[name].update(dep["name"] for dep in deps)

    # Everything outside a workspace member is a shared input.
    shared = hashlib.sha256()
    owners = {"pkgs/" + path: name for path, name in members.items()}
    for entry in tree.split(b"\0"):
        if not entry:
            continue
        path = os.fsdecode(entry.split(b"\t", 1)[1])
        parent = path.rpartition("/")[0]
        while parent and parent not in owners:
            parent = parent.rpartition("/")[0]
        if parent:
            records[owners[parent]].append(hashlib.sha256(entry).hexdigest())
        else:
            shared.update(entry + b"\0")
    common = digest(
        [base, shared.hexdigest(), {k: v for k, v in lock.items() if k != "package"}]
    )
    packages = {name: digest(data) for name, data in records.items()}
    keys = {}
    for path, name in members.items():
        pending = {name, "swarmauri-monorepo"}
        inputs = {}
        while pending:
            dep = pending.pop()
            inputs[dep] = packages[dep]
            pending.update(edges[dep] - inputs.keys())
        keys[path] = digest([common, path, inputs])[:32]
    return keys


def api(endpoint):
    url = f"{os.environ['GITHUB_API_URL']}/repos/{os.environ['GITHUB_REPOSITORY']}/{endpoint}"
    request = Request(
        url, headers={"Authorization": "Bearer " + os.environ["GH_TOKEN"]}
    )
    with urlopen(request, timeout=10) as response:
        return json.load(response)


def successful_jobs(pr, wanted=None):
    deadline = monotonic() + 15
    query = urlencode(
        {
            "branch": pr["head"]["ref"],
            "event": "pull_request",
            "status": "completed",
            "per_page": 5,
        }
    )
    runs = api("actions/workflows/pr-change-validation.yml/runs?" + query)
    for run in runs["workflow_runs"]:
        # GitHub can drop pull_requests associations after a subsequent push.
        if (
            run["display_title"]
            != f"Validate PR #{pr['number']} on {pr['base']['sha']}"
            or run["head_repository"]["full_name"] != os.environ["GITHUB_REPOSITORY"]
        ):
            continue
        for page in range(1, 12):
            if monotonic() >= deadline:
                print("Evidence lookup budget reached. Testing unmatched packages.")
                return
            jobs = api(f"actions/runs/{run['id']}/jobs?per_page=100&page={page}")[
                "jobs"
            ]
            for job in jobs:
                if job["conclusion"] == "success" and any(
                    step["name"] == "Run Pytests" and step["conclusion"] == "success"
                    for step in job.get("steps", [])
                ):
                    yield job["name"], job["html_url"]
                    if wanted is not None:
                        wanted.discard(job["name"])
                        if not wanted:
                            return
            if len(jobs) < 100:
                break


def filter_matrix(entries):
    if not entries or os.getenv("REUSE_TESTS") != "true":
        return entries
    try:
        pr = json.loads(Path(os.environ["GITHUB_EVENT_PATH"]).read_text())[
            "pull_request"
        ]
        if pr["head"]["repo"]["full_name"] != os.environ["GITHUB_REPOSITORY"]:
            return entries
        with open("pkgs/uv.lock", "rb") as stream:
            lock = tomllib.load(stream)
        tree = subprocess.check_output(["git", "ls-tree", "-rz", "HEAD"])
        keys = fingerprints(lock, tree, pr["base"]["sha"])
        wanted = {
            f"branch-checks / run-tests ({path}, {keys[path]})"
            for entry in entries
            if (path := entry["package_path"]) in keys
        }
        passed = dict(successful_jobs(pr, wanted)) if wanted else {}
    except (
        OSError,
        ValueError,
        KeyError,
        TypeError,
        subprocess.SubprocessError,
    ) as error:
        print(
            f"Prior test evidence unavailable ({type(error).__name__}). Testing all packages."
        )
        return entries
    remaining = []
    for entry in entries:
        path = entry["package_path"]
        key = keys.get(path)
        if key and (url := passed.get(f"branch-checks / run-tests ({path}, {key})")):
            print(f"Reusing {path} from {url}")
        else:
            remaining.append(dict(entry, tests=key or "uncached"))
    return remaining
