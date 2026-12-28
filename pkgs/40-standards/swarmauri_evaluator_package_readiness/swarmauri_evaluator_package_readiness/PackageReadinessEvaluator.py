"""Static review of an explicit package scope. No imports from the target."""

import ast
import json
import os
import tomllib
from dataclasses import dataclass, field
from hashlib import sha256
from pathlib import Path
from typing import Literal
from uuid import uuid4

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators import (
    CheckBase,
    CompositeEvaluatorBase,
    StructuredEvaluatorBase,
)
import swarmauri_evaluationrecords_default as default_records
from swarmauri_evaluationrecords_default import (
    CheckResult,
    EvaluationContext,
    Evidence,
    Expectation,
    Finding,
    EvaluationObservation,
    SubjectRef,
)

REGISTRY = "pkgs/80-facades/swarmauri/swarmauri/plugin_citizenship_registry.py"
WORKSPACE = "pkgs/pyproject.toml"
IGNORE = {
    ".git",
    ".venv",
    ".uv-cache",
    ".pytest_cache",
    ".mypy_cache",
    ".tox",
    ".nox",
    ".benchmarks",
    ".ruff_cache",
    "__pycache__",
    "node_modules",
    "dist",
    "build",
}


@dataclass(frozen=True)
class PackageReview:
    root: Path
    package: str
    sdk: bool = True
    public: dict[str, str] = field(default_factory=dict)
    private: frozenset[str] = frozenset()
    require_tests: bool = True
    evidence: dict[str, dict[str, str]] = field(default_factory=dict)
    excluded: bool = False
    require_readme_check: bool = False


def confined(root: Path, name: str) -> Path:
    relative = Path(name)
    if relative.anchor or ".." in relative.parts or ":" in name:
        raise ValueError("Expected a repository-relative path")
    target = (root / relative).resolve()
    if not target.is_relative_to(root):
        raise ValueError("Path outside review root")
    return target


def _raise(error):
    raise error


class Snapshot:
    """Read each relevant file once and bind observations to those bytes."""

    def __init__(self, review: PackageReview):
        root = review.root.resolve(strict=True)
        folder = confined(root, review.package)
        if not folder.is_dir():
            raise NotADirectoryError(review.package)
        self.package = folder.relative_to(root).as_posix()
        self.files = {}
        self.errors = {}
        size = 0

        def collect(name):
            nonlocal size
            path = confined(root, name)
            try:
                if not path.is_file():
                    return
                length = path.stat().st_size
                size += length
                if (
                    length > 4_000_000
                    or size > 32_000_000
                    or len(self.files) >= 3000
                ):
                    raise ValueError("Review scope exceeds limits")
                self.files[name] = path.read_bytes()
            except OSError as exc:
                self.errors[name] = type(exc).__name__

        for directory, dirs, files in os.walk(folder, onerror=_raise):
            dirs[:] = sorted(d for d in dirs if d not in IGNORE)
            for d in dirs:
                path = Path(directory) / d
                if path.resolve() != path:
                    raise ValueError("Linked directory in package")
            for name in sorted(files):
                path = Path(directory) / name
                collect(path.relative_to(root).as_posix())
        if review.sdk:
            for name in (REGISTRY, WORKSPACE, "index.toml", "AGENTS.md"):
                collect(name)
        self.revision = sha256(
            json.dumps(
                {
                    **{
                        n: sha256(v).hexdigest() for n, v in self.files.items()
                    },
                    **self.errors,
                },
                sort_keys=True,
            ).encode()
        ).hexdigest()

    def local(self, name):
        return (Path(self.package) / name).as_posix()

    def text(self, name):
        return self.files[name].decode("utf-8-sig")


def resolve_export(snap, module, attr, seen=frozenset()):
    """Follow local from-imports without executing the reviewed package."""
    stem = module.replace(".", "/")
    candidates = [
        snap.local(prefix + stem + suffix)
        for prefix in ("", "src/")
        for suffix in ("/__init__.py", ".py")
    ]
    path = next((p for p in candidates if p in snap.files), candidates[0])
    key = (module, attr)
    if key in seen or len(seen) >= 32:
        return path, None
    try:
        tree = ast.parse(snap.text(path))
    except KeyError:
        return path, None
    except (SyntaxError, UnicodeError):
        return path, False
    for node in reversed(tree.body):
        if isinstance(
            node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            if node.name == attr:
                return path, True
        # Later bindings invalidate an earlier definition or import.
        if isinstance(
            node, (ast.Assign, ast.AnnAssign, ast.AugAssign, ast.Delete)
        ):
            if any(
                isinstance(n, ast.Name)
                and n.id == attr
                and isinstance(n.ctx, (ast.Store, ast.Del))
                for n in ast.walk(node)
            ):
                return path, None
        if not isinstance(node, (ast.ImportFrom, ast.Import)):
            continue
        for alias in node.names:
            if alias.name == "*":
                return path, None
            if (alias.asname or alias.name) != attr:
                continue
            if isinstance(node, ast.Import) or not node.module:
                return path, None
            target = node.module
            if node.level:
                package = (
                    module
                    if path.endswith("/__init__.py")
                    else module.rpartition(".")[0]
                )
                parts = package.split(".")
                if not package or node.level > len(parts):
                    return path, None
                target = ".".join(
                    parts[: len(parts) + 1 - node.level] + [target]
                )
            return resolve_export(snap, target, alias.name, seen | {key})
    return path, None


class PresenceCheck(CheckBase):
    """Evaluate a single expectation with an explicit unknown state."""

    def evaluate(self, subject, **kwargs):
        criterion, observation, ok, category, action, item = subject
        status = "unknown" if ok is None else "pass" if ok else "fail"
        finding = None
        if not ok:
            key = json.dumps(
                [kwargs["package"], criterion.id, item], separators=(",", ":")
            )
            finding = Finding(
                key,
                category,
                "advisory"
                if not criterion.mandatory
                else "verify"
                if ok is None
                else "blocker",
                action,
                "Re-run " + criterion.id + " on the updated snapshot",
                item,
            )
        return CheckResult(
            criterion,
            status,
            "confirmed" if ok else category,
            observation,
            finding,
        )


def registry_entries(text):
    entries = {}
    for node in ast.walk(ast.parse(text)):
        if (
            isinstance(node, ast.AnnAssign)
            and isinstance(node.target, ast.Name)
            and node.target.id.endswith("_CLASS_REGISTRY")
            and isinstance(node.value, ast.Dict)
        ):
            for k, v in zip(node.value.keys, node.value.values):
                if isinstance(k, ast.Constant) and isinstance(v, ast.Constant):
                    entries[k.value] = v.value
    return entries


@ComponentBase.register_type(
    StructuredEvaluatorBase, "PackageReadinessEvaluator"
)
class PackageReadinessEvaluator(CompositeEvaluatorBase):
    records = default_records
    type: Literal["PackageReadinessEvaluator"] = "PackageReadinessEvaluator"

    def evaluate(self, subject: PackageReview, **kwargs):
        snap = Snapshot(subject)
        policy = sha256(
            json.dumps(
                [
                    subject.sdk,
                    subject.public,
                    sorted(subject.private),
                    subject.require_tests,
                    subject.excluded,
                    subject.require_readme_check,
                ],
                sort_keys=True,
            ).encode()
        ).hexdigest()
        context = EvaluationContext(
            SubjectRef("package", snap.package, snap.revision),
            snap.package,
            "sdk-v1/" + policy,
            str(uuid4()),
            {"package_readiness": "0.1.0"},
        )
        rows = []
        check = PresenceCheck()

        def record(
            key,
            path,
            ok,
            expected,
            action,
            category="missing",
            value=None,
            level="observed",
            source="review profile",
            authority="policy",
            digest="",
        ):
            if path in snap.errors:
                ok = None
                category = "unreadable"
            evidence = Evidence(
                path,
                snap.revision,
                "static" if level == "observed" else "report",
                level if ok is not None else "unavailable",
                sha256(snap.files[path]).hexdigest()
                if path in snap.files
                else digest,
            )
            obs = EvaluationObservation(
                str(value if value is not None else ok), evidence
            )
            rows.append(
                check.evaluate(
                    (
                        Expectation(
                            key,
                            expected,
                            source,
                            required=authority != "suggestion",
                            authority=authority,
                        ),
                        obs,
                        ok,
                        category,
                        action,
                        path,
                    ),
                    package=snap.package,
                )
            )

        def manifest(path):
            try:
                return tomllib.loads(snap.text(path))
            except (UnicodeError, tomllib.TOMLDecodeError):
                record(
                    "parse:" + path,
                    path,
                    False,
                    "valid TOML",
                    "Repair malformed TOML",
                    "invalid",
                )
            except KeyError:
                record(
                    "manifest:" + path,
                    path,
                    False,
                    "manifest",
                    "Restore manifest",
                )
            return {}

        py = snap.local("pyproject.toml")
        project = manifest(py).get("project", {})
        name = project.get("name") if isinstance(project, dict) else None
        if not isinstance(name, str) or not name.strip():
            name = None
        record(
            "project.name",
            py,
            bool(name),
            "distribution name",
            "Declare the project name",
            value=name,
        )
        for file in ("README.md", "LICENSE", "NOTICE"):
            path = snap.local(file)
            record(
                "file:" + file, path, path in snap.files, file, "Add " + file
            )
        if subject.sdk and not subject.excluded:
            uv = manifest(WORKSPACE).get("tool", {}).get("uv", {})
            member = snap.package.removeprefix("pkgs/")
            record(
                "workspace.member",
                WORKSPACE,
                member in uv.get("workspace", {}).get("members", []),
                member,
                "Register the workspace member",
            )
            record(
                "workspace.source",
                WORKSPACE,
                uv.get("sources", {}).get(name, {}).get("workspace") is True,
                str(name),
                "Declare a workspace source",
            )
            packages = manifest("index.toml").get("packages", [])
            record(
                "index",
                "index.toml",
                any(
                    x.get("path") == snap.package and x.get("name") == name
                    for x in packages
                ),
                snap.package,
                "Align package path and name in index.toml",
            )
        declared = (
            project.get("entry-points", {})
            if isinstance(project, dict)
            else {}
        )
        if not isinstance(declared, dict) or any(
            not isinstance(entries, dict) for entries in declared.values()
        ):
            record(
                "entry-points",
                py,
                False,
                "entry point tables",
                "Repair entry point declarations",
                "invalid",
            )
            declared = {}
        if subject.private.intersection(subject.public):
            raise ValueError("Conflicting public and private entries")
        expected = {
            f"{g}.{n}": v
            for g, entries in declared.items()
            if g.startswith("swarmauri.")
            for n, v in entries.items()
        }
        expected.update(subject.public)
        for key, target in sorted(expected.items()):
            group, _, symbol = key.rpartition(".")
            actual = declared.get(group, {}).get(symbol)
            valid = (
                isinstance(target, str)
                and target.count(":") == 1
                and all(
                    x.isidentifier()
                    for x in target.replace(":", ".").split(".")
                )
            )
            record(
                "entry:" + key,
                py,
                valid and actual == target,
                str(target),
                "Correct the declared entry point",
                "invalid" if actual else "missing",
                actual,
            )
            if not valid:
                continue
            module, attr = target.split(":")
            path, exported = resolve_export(snap, module, attr)
            record(
                "export:" + key,
                path,
                exported,
                attr,
                "Verify export using an isolated installed import",
                "unresolved" if exported is None else "invalid",
            )
            if subject.sdk and key not in subject.private:
                try:
                    entry = registry_entries(snap.text(REGISTRY)).get(key)
                    matches = entry == target.replace(":", ".")
                except (KeyError, SyntaxError, UnicodeError):
                    matches = None
                    entry = None
                record(
                    "registry:" + key,
                    REGISTRY,
                    matches,
                    target.replace(":", "."),
                    "Check facade mapping and run the focused registry test",
                    "unavailable"
                    if matches is None
                    else "invalid"
                    if entry
                    else "missing",
                    entry,
                    source=py,
                    authority="explicit"
                    if key in subject.public
                    else "suggestion",
                )
        if subject.require_tests:
            path = snap.local("tests")
            exists = any(
                n.startswith(path + "/")
                and (
                    Path(n).name.startswith("test_") or n.endswith("_test.py")
                )
                and n.endswith(".py")
                for n in snap.files
            )
            record(
                "tests.present",
                path,
                exists,
                "test files",
                "Add behavioral tests",
            )
        for kind, required in [
            ("pytest", subject.require_tests),
            ("readme", subject.require_readme_check),
        ]:
            if required:
                report = subject.evidence.get(kind, {})
                fresh = (
                    report.get("revision") == snap.revision
                    and report.get("package") == snap.package
                    and not snap.errors
                    and report.get("location")
                )
                status = report.get("status")
                ok = (
                    status == "pass"
                    if fresh and status in {"pass", "fail"}
                    else None
                )
                record(
                    "validation:" + kind,
                    report.get("location", kind),
                    ok,
                    "passing " + kind,
                    "Run " + kind + " for this snapshot",
                    "unverified" if ok is None else "invalid",
                    status,
                    "verified",
                    digest=report.get("digest", ""),
                )
        return self.aggregate(context, rows)
