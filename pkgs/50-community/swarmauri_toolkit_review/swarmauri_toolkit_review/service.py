"""Read-only review operations shared by the SDK, CLI and MCP."""

import json
import os
from hashlib import sha256
import re
import subprocess
from pathlib import Path
from typing import Literal
from .quality import evaluate_quality
from .collector import discover_quality
from .repository import review_repository

from pydantic import BaseModel, ConfigDict, Field, TypeAdapter
from swarmauri_core.evaluator_results import EvaluationResult
from swarmauri_base.evaluators.CompositeEvaluatorBase import leaves
from swarmauri_evaluator_missingness import (
    DataCheck,
    WorkCheck,
    PackageCheck,
    MissingnessEvaluator,
)
from swarmauri_evaluator_package_readiness import (
    PackageReview,
    PackageReadinessEvaluator,
)
from swarmauri_evaluator_package_readiness.PackageReadinessEvaluator import (
    confined,
)


class Request(BaseModel):
    model_config = ConfigDict(extra="forbid")


class Scope(Request):
    brief: bool = Field(
        False, description="Include a focused verification plan"
    )
    editable: tuple[str, ...] = Field(
        default=(),
        description="Editable local sources, or * for all",
    )
    focus: Literal["discovery", "migration", "dependencies"] = "discovery"
    symbol: str | None = None
    consumer: str | None = None
    standalone: bool = False
    discover: str | None = Field(
        default=None,
        description="Scan a relative directory for integration leads",
    )
    require_public: bool = Field(
        default=False,
        description="Check that every direct SDK entry has a facade mapping",
    )
    limit: int = Field(default=100, ge=1, le=500)
    base: str | None = None
    packages: list[str] = Field(default_factory=list, max_length=100)


class Package(Request):
    package: str
    sdk: bool = True
    public: dict[str, str] = {}
    private: frozenset[str] = frozenset()
    require_tests: bool = True
    require_readme_check: bool = False
    excluded: bool = False
    revision: str | None = None
    reports: dict[Literal["pytest", "readme"], str] = {}


class Work(Request):
    requirements: list[str] = Field(min_length=1)
    supplied: dict[str, str] = {}
    absent: list[str] = []


class Missing(Request):
    kind: Literal["data", "work", "package"]
    inputs: dict = Field(
        description=(
            "Data uses data, fields and baseline. Work accepts "
            "requirements/satisfied, evidence/supplied, steps/completed. "
            "Package uses root, files and entry_points."
        ),
        examples=[
            {
                "data": [{"email": "a"}],
                "fields": ["id", "email"],
                "baseline": {"id": 0, "email": 1},
            }
        ],
    )


class Compare(Request):
    before: EvaluationResult
    after: EvaluationResult


class Rank(Request):
    reports: list[EvaluationResult] = Field(min_length=1, max_length=100)


class Verify(Request):
    before: EvaluationResult
    current: Package


def review_scope(root, request: Scope):
    """Identify scoped SDK packages independently of the workspace manifest."""

    if request.brief and request.discover is None:
        raise ValueError("Brief requires discovery")
    if request.editable and (
        request.focus != "dependencies" or not request.consumer
    ):
        raise ValueError("Editable checks require a dependency consumer")
    if request.focus != "migration" and request.symbol is not None:
        raise ValueError("Only migrations accept a symbol")
    if request.focus != "dependencies" and (
        request.consumer or request.standalone
    ):
        raise ValueError("Only dependency checks accept a consumer")
    if request.standalone and not request.consumer:
        raise ValueError("Specify the standalone consumer manifest")
    if request.focus != "discovery" and (
        request.require_public or request.discover is None
    ):
        raise ValueError("Focused checks require a discovery directory")
    if request.discover is not None:
        from .discovery import discover

        if request.base is not None or request.packages:
            raise ValueError(
                "Discovery cannot be combined with package selection"
            )
        directory = confined(root, request.discover)
        if not directory.is_dir():
            raise ValueError("Expected directory")
        consumer = None
        if request.consumer:
            manifest = confined(directory, request.consumer)
            if manifest.name != "pyproject.toml" or not manifest.is_file():
                raise ValueError("Expected consumer manifest")
            consumer = manifest.relative_to(directory).as_posix()
        result = discover(
            directory,
            request.limit,
            request.require_public,
            focus=request.focus,
            symbol=request.symbol,
            consumer=consumer,
            standalone=request.standalone,
            editable=request.editable,
        )
        confirmation = result.pop("confirmation", None)
        if request.brief:
            from .brief import brief

            result["brief"] = brief(result)
            if confirmation:
                result["route"] = "confirm"
                result["brief"] = dict(proposed={}, confirmation=confirmation)
        return result
    if request.require_public:
        raise ValueError("Public discovery requires a discovery directory")

    def git(*args):
        proc = subprocess.run(
            [
                "git",
                "--no-optional-locks",
                "-c",
                "core.fsmonitor=false",
                *args,
            ],
            cwd=root,
            capture_output=True,
            timeout=15,
            check=True,
        )
        if len(proc.stdout) > 4_000_000:
            raise ValueError("Git output exceeds the review limit")
        return proc.stdout.decode().rstrip("\x00\n")

    paths = set(request.packages)
    base = None
    unresolved = []
    if request.base:
        if not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9_./~^-]*", request.base):
            raise ValueError("Invalid revision")
        base = git("rev-parse", "--verify", request.base + "^{commit}")
        files = git(
            "diff",
            "--no-ext-diff",
            "--no-textconv",
            "--name-only",
            "--no-renames",
            "-z",
            base,
            "--",
        ).split("\0")
        files += git("ls-files", "--others", "--exclude-standard", "-z").split(
            "\0"
        )
        for name in filter(None, files):
            parts = Path(name).parts
            if len(parts) > 3 and parts[0] == "pkgs":
                paths.add(Path(*parts[:3]).as_posix())
            else:
                unresolved.append(name)
    elif not paths:
        paths = {
            folder.relative_to(root).as_posix()
            for folder in root.glob("pkgs/[0-9]*-*/swarmauri_*")
            if folder.is_dir()
        }
    found = []
    for path in sorted(paths):
        if confined(root, path + "/pyproject.toml").is_file():
            found.append(path)
        else:
            unresolved.append(path)
    snapshots = {}
    if request.packages or request.base:
        from swarmauri_evaluator_package_readiness import Snapshot

        for path in found[:100]:
            try:
                snapshots[path] = Snapshot(PackageReview(root, path)).revision
            except (OSError, ValueError):
                unresolved.append(path)
    return {
        "snapshots": snapshots,
        "snapshot_limit_reached": bool(request.packages or request.base)
        and len(found) > 100,
        "base": base,
        "packages": found[:1000],
        "unresolved": sorted(unresolved)[:100],
        "truncated": len(found) > 1000 or len(unresolved) > 100,
        "policy_sources": ["AGENTS.md", "pkgs/pyproject.toml", "index.toml"],
    }


def review_package(root, request: Package):
    """Assess a package. Static observations alone cannot verify execution."""
    params = request.model_dump(exclude={"revision", "reports"})
    # Only the launching host can pin validator artifacts. The reviewed
    # repository and the tool request cannot promote their own claims.
    trusted = set(os.getenv("SWARMAURI_REVIEW_EVIDENCE_SHA256", "").split(","))
    evidence = {}
    for kind, location in request.reports.items():
        path = confined(root, location)
        if not path.is_file() or path.stat().st_size > 64000:
            continue
        raw = path.read_bytes()
        digest = sha256(raw).hexdigest()
        if digest in trusted:
            record = json.loads(raw)
            if (
                record.get("validator") == kind
                and record.get("command")
                and record.get("exit_code") in (0, 1)
            ):
                evidence[kind] = {
                    "location": location,
                    "digest": digest,
                    "revision": record["revision"],
                    "package": record["package"],
                    "status": "pass"
                    if record["exit_code"] == 0
                    and record.get("status") == "pass"
                    else "fail",
                }
    params["evidence"] = evidence
    result = PackageReadinessEvaluator().evaluate(
        PackageReview(root=root, **params)
    )
    if (
        request.revision
        and request.revision != result.context.subject.revision
    ):
        raise ValueError("Stale snapshot")
    return TypeAdapter(EvaluationResult).dump_python(result, mode="json")


def review_work(root, request: Work):
    """Separate absent artifacts from unverified claims."""
    required = set(request.requirements)
    if (
        not all(r.strip() for r in required)
        or set(request.absent) & request.supplied.keys()
    ):
        raise ValueError("Empty or contradictory work criteria")
    observations = {}
    for key in sorted(required):
        if key in request.absent:
            observations[key] = "reported absent"
        elif key in request.supplied:
            path = confined(root, request.supplied[key])
            observations[key] = (
                "artifact present, content unverified"
                if path.is_file()
                else "artifact missing"
            )
        else:
            observations[key] = "unknown"
    return {
        "verdict": "blocked"
        if any(
            v in {"artifact missing", "reported absent"}
            for v in observations.values()
        )
        else "indeterminate",
        "observations": observations,
    }


def review_missingness(root, request: Missing):
    """Compare aligned rates, distances and divergence."""
    data = request.inputs.copy()
    if request.kind == "package":
        data["root"] = confined(root, data.get("root", "."))
    if request.kind == "data":
        rows = data.get("data")
        if (
            isinstance(rows, list)
            and len(rows)
            * max(
                len(data.get("fields", [])),
                len({k for row in rows if isinstance(row, dict) for k in row}),
            )
            > 100000
        ):
            raise ValueError("Data scope exceeds the review limit")
    check = {"package": PackageCheck, "work": WorkCheck, "data": DataCheck}[
        request.kind
    ](**data)
    return MissingnessEvaluator().evaluate_detailed(check)


def compare_reviews(root, request: Compare):
    """Show regressions and recoveries only for aligned criteria."""
    a, b = request.before, request.after
    if (
        a.context.subject.id,
        a.context.subject.kind,
        a.context.policy,
        a.context.versions,
    ) != (
        b.context.subject.id,
        b.context.subject.kind,
        b.context.policy,
        b.context.versions,
    ):
        raise ValueError("Incomparable subject, policy or evaluator versions")

    def index(report):
        result = {}
        for row in leaves(report.children):
            key = (row.criterion.id, row.criterion.version)
            if key in result:
                raise ValueError("Ambiguous duplicate criterion")
            result[key] = row
        return result

    left, right = index(a), index(b)
    changes = {
        key: []
        for key in (
            "new",
            "persistent",
            "resolved",
            "unverified",
            "added",
            "removed",
            "unchanged",
        )
    }
    for key in sorted(left.keys() | right.keys()):
        if key not in left:
            change = "added"
        elif key not in right:
            change = "removed"
        else:
            old, now = left[key], right[key]
            evidence = now.observation.evidence
            if (
                old.criterion != now.criterion
                or old.observation.evidence.revision
                != a.context.subject.revision
                or old.observation.evidence.level
                not in {"verified", "observed"}
                or evidence.revision != b.context.subject.revision
                or evidence.level not in {"verified", "observed"}
                or now.outcome not in {"pass", "fail"}
            ):
                change = "unverified"
            elif now.outcome == "fail":
                change = (
                    "persistent"
                    if old.outcome == "fail"
                    else "new"
                    if old.outcome == "pass"
                    else "unverified"
                )
            else:
                change = (
                    "resolved"
                    if old.outcome == "fail"
                    else "unchanged"
                    if old.outcome == "pass"
                    else "unverified"
                )
        changes[change].append(key[0])
    return changes


def prioritize_findings(root, request: Rank):
    """Group confirmed blockers ahead of verification tasks and suggestions."""
    groups = {}
    for report in request.reports:
        for row in leaves(report.children):
            f = row.finding
            if f:
                key = (f.severity, f.action, row.criterion.id)
                groups.setdefault(key, set()).add(report.context.subject.id)
    priority = {"blocker": 0, "verify": 1, "advisory": 2}
    return {
        "actions": [
            {
                "severity": k[0],
                "action": k[1],
                "criterion": k[2],
                "packages": sorted(groups[k]),
            }
            for k in sorted(
                groups, key=lambda k: (priority[k[0]], -len(groups[k]), k)
            )
        ]
    }


def verify_findings(root, request: Verify):
    """Re-evaluate the working tree and compare with the earlier scope."""
    report = review_package(root, request.current)
    return {
        "current": report,
        "changes": compare_reviews(
            root, Compare(before=request.before, after=report)
        ),
    }


OPERATIONS = {
    fn.__name__: fn
    for fn in (
        discover_quality,
        evaluate_quality,
        review_repository,
        review_scope,
        review_package,
        review_work,
        review_missingness,
        compare_reviews,
        prioritize_findings,
        verify_findings,
    )
}


def invoke(root: Path, name: str, request: dict):
    if len(json.dumps(request)) > 2_000_000:
        raise ValueError("Request too large")
    fn = OPERATIONS[name]
    result = fn(
        root.resolve(strict=True),
        fn.__annotations__["request"].model_validate(request),
    )
    if len(json.dumps(result)) > 2_000_000:
        raise ValueError("Result too large. Narrow the review scope.")
    return result
