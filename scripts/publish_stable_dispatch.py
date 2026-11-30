"""Drive the approved Swarmauri 0.11.0 manifest through the batch publisher."""

import concurrent.futures
import json
import os
import re
import sys
import time
import tomllib
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path

MANIFEST = Path("docs/releases/swarmauri-0.11.0-finalization.json")
FACADE = "80-facades/swarmauri"
WORKFLOW = "v0.10.0_mono_prepare_validate_publish_batch.yaml"
REPO = "swarmauri/swarmauri-sdk"
BRANCH = "fxxx/publish-0.11.0"


def request_json(url, *, github=False, data=None, absent_ok=False):
    headers = {"User-Agent": "swarmauri-sdk-stable-release"}
    if github:
        headers.update(
            Accept="application/vnd.github+json",
            Authorization=f"Bearer {os.environ['GH_TOKEN']}",
            **{"X-GitHub-Api-Version": "2022-11-28"},
        )
    else:
        headers["Cache-Control"] = "no-cache"
    if data is not None:
        headers["Content-Type"] = "application/json"
    request = urllib.request.Request(url, json.dumps(data).encode() if data else None, headers)
    for attempt in range(4):
        try:
            with urllib.request.urlopen(request, timeout=25) as response:
                body = response.read()
                return json.loads(body) if body else None
        except urllib.error.HTTPError as error:
            if absent_ok and error.code == 404:
                return None
            if data is not None or error.code not in {429, 500, 502, 503, 504} or attempt == 3:
                raise
        except (urllib.error.URLError, TimeoutError):
            if data is not None or attempt == 3:
                raise
        time.sleep(2**attempt)


def github(path, data=None):
    return request_json(f"https://api.github.com/repos/{REPO}/{path}", github=True, data=data)


def load_scope():
    manifest = json.loads(MANIFEST.read_text(encoding="utf-8"))
    order = [member for batch in manifest["batches"] for member in batch["members"]]
    scope = {row["member"]: row for row in manifest["scope"]}
    if (
        len(order) != 314 or len(scope) != 314 or set(order) != set(scope)
        or order[-1] != FACADE or any(member.startswith("90-deprecated/") for member in order)
    ):
        raise RuntimeError("Release manifest has unexpected scope or facade order")
    for member in order:
        metadata = tomllib.loads((Path("pkgs") / member / "pyproject.toml").read_text(encoding="utf-8"))["project"]
        if (metadata["name"], metadata["version"]) != (scope[member]["package"], scope[member]["version"]):
            raise RuntimeError(f"Manifest and package metadata differ for {member}")
    return [scope[member] for member in order]


def has_artifacts(row):
    name = re.sub(r"[-_.]+", "-", row["package"]).lower()
    version = urllib.parse.quote(row["version"])
    release = request_json(
        f"https://pypi.org/pypi/{name}/{version}/json?verify={time.time_ns()}",
        absent_ok=True,
    )
    return release is not None and {"sdist", "bdist_wheel"} <= {
        item["packagetype"] for item in release["urls"] if not item["yanked"]
    }


def missing(scope):
    with concurrent.futures.ThreadPoolExecutor(max_workers=10) as pool:
        return [row["member"] for row, exists in zip(scope, pool.map(has_artifacts, scope)) if not exists]


def dispatch(slot, members):
    if not 1 <= len(members) <= 256:
        raise RuntimeError("Publication request must fit in one GitHub Actions matrix")
    index = f"stable-{os.environ['GITHUB_RUN_ID']}-{slot}"
    title = f"v0.10.0-prepare-validate-publish-batch-{index}"
    query = urllib.parse.urlencode({"branch": BRANCH, "event": "workflow_dispatch", "per_page": 30})
    endpoint = f"actions/workflows/{WORKFLOW}"

    def locate():
        page = github(f"{endpoint}/runs?{query}")["workflow_runs"]
        return next((run for run in page if run["display_title"] == title), None)

    existing = locate()
    if existing is not None:
        return verify_run(existing)["id"]
    active = [run for run in github(f"{endpoint}/runs?per_page=30")["workflow_runs"] if run["status"] != "completed"]
    if active:
        raise RuntimeError(f"Another batch publisher is active: {active[0]['html_url']}")
    if github(f"git/ref/heads/{BRANCH}")["object"]["sha"] != os.environ["GITHUB_SHA"]:
        raise RuntimeError("The publication branch moved after this dispatcher started")
    try:
        github(f"{endpoint}/dispatches", data={
            "ref": BRANCH,
            "inputs": {
                "members_json": json.dumps(members, separators=(",", ":")),
                "batch_index": index,
                "batch_label": slot,
                "bump_type": "preserve",
                "cadence_seconds": "0",
                "publish_mode": "trusted",
            },
        })
    except urllib.error.HTTPError as error:
        if error.code < 500:
            raise
    except (urllib.error.URLError, TimeoutError):
        pass  # Reconcile an uncertain dispatch before any further mutation.
    for _ in range(36):
        run = locate()
        if run:
            run = verify_run(run)
            print(f"Dispatched {len(members)} packages: {run['html_url']}", flush=True)
            return run["id"]
        time.sleep(5)
    raise RuntimeError(f"Unable to confirm dispatch {title}")


def verify_run(run):
    if run["head_sha"] != os.environ["GITHUB_SHA"] or run["head_branch"] != BRANCH:
        raise RuntimeError(f"Unexpected branch or source revision in run {run['id']}")
    return run


def wait_for_run(run_id, minutes, *, allow_pending=False):
    deadline = time.monotonic() + minutes * 60
    previous_status = None
    while time.monotonic() < deadline:
        run = verify_run(github(f"actions/runs/{run_id}"))
        if run["status"] != previous_status:
            print(f"{run['html_url']}: {run['status']} {run.get('conclusion') or ''}", flush=True)
            previous_status = run["status"]
        if run["status"] == "completed":
            if run["conclusion"] != "success":
                raise RuntimeError(f"Batch concluded {run['conclusion']}: {run['html_url']}")
            return
        time.sleep(30)
    if not allow_pending:
        raise RuntimeError(f"Batch {run_id} is still active; reconcile it before dispatching anything else")


def main(mode):
    scope = load_scope()
    if mode == "plan":
        pending = missing(scope)
        print(json.dumps({"verified": len(scope) - len(pending), "pending": pending}))
        return
    if os.environ["GITHUB_REPOSITORY"] != REPO or os.environ["GITHUB_REF_NAME"] != BRANCH:
        raise RuntimeError("This manifest can only publish from its isolated release branch")
    if mode == "start":
        pending = missing(scope)
        bulk = [member for member in pending if member != FACADE]
        if bulk and FACADE not in pending:
            raise RuntimeError("The facade is already on PyPI while prerequisites are missing")
        print(f"Verified {len(scope) - len(pending)} exact releases on PyPI", flush=True)
        run_id = dispatch("bulk", bulk) if bulk else ""
        with open(os.environ["GITHUB_OUTPUT"], "a", encoding="utf-8") as output:
            print(f"bulk_run={run_id}", file=output)
        if run_id:
            wait_for_run(run_id, 225, allow_pending=True)
        return
    if mode != "finish":
        raise ValueError(f"Unknown mode: {mode}")
    if os.environ.get("BULK_RUN"):
        wait_for_run(os.environ["BULK_RUN"], 320)
    if incomplete := missing(scope[:-1]):
        raise RuntimeError(f"Facade held because {len(incomplete)} prerequisites are missing: {incomplete}")
    if not has_artifacts(scope[-1]):
        wait_for_run(dispatch("facade", [FACADE]), 20)
    if incomplete := missing(scope):
        raise RuntimeError(f"Release verification failed: {incomplete}")
    message = f"Verified all {len(scope)} exact releases on PyPI with an unyanked wheel and sdist."
    print(message, flush=True)
    with open(os.environ["GITHUB_STEP_SUMMARY"], "a", encoding="utf-8") as summary:
        print(message, file=summary)


if __name__ == "__main__":
    main(sys.argv[1])
