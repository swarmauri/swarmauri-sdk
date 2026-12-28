"""Portable, bounded checks. Never execute commands or load project code."""

import json
import tomllib
from pathlib import Path

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_evaluator_package_readiness.PackageReadinessEvaluator import (
    confined,
)


MARKERS = {
    "pyproject.toml": "python",
    "index.toml": "index",
    "package.json": "node",
    "pnpm-workspace.yaml": "pnpm",
    "pnpm-lock.yaml": "pnpm",
    "package-lock.json": "npm",
    "yarn.lock": "yarn",
    "uv.lock": "uv",
    "Cargo.toml": "rust",
    "go.mod": "go",
    ".ssot/registry.json": "ssot",
    "AGENTS.md": "instructions",
}


class KeyCheck(BaseModel):
    model_config = ConfigDict(extra="forbid")
    file: str
    keys: list[str] = Field(min_length=1, max_length=16)


class Repository(BaseModel):
    model_config = ConfigDict(extra="forbid")
    directory: str = "."
    required: list[str] = Field(
        default_factory=list,
        max_length=100,
        description="Required nonempty files relative to directory",
    )
    fields: list[KeyCheck] = Field(
        default_factory=list,
        max_length=100,
        description="Required nonempty keys in JSON or TOML objects",
    )
    scripts: list[str] = Field(
        default_factory=list,
        max_length=50,
        description="Required package.json scripts. Never executed.",
    )


def _unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("Duplicate JSON member")
    return result


def _reject(value):
    raise ValueError("Invalid JSON constant")


def _read(path, parse):
    if not path.is_file():
        return "not_file" if path.exists() else "absent", None
    if not path.stat().st_size:
        return "empty", None
    if not parse:
        return "present", None
    with path.open("rb") as stream:
        raw = stream.read(2_000_001)
    if len(raw) > 2_000_000:
        return "too_large", None
    text = raw.decode("utf-8-sig")
    if not text.strip():
        return "empty", None
    if path.suffix == ".toml":
        data = tomllib.loads(text)
    else:
        data = json.loads(
            text, object_pairs_hook=_unique, parse_constant=_reject
        )
    if not isinstance(data, dict):
        return "not_object", None
    return "parsed", data


def review_repository(root: Path, request: Repository):
    """Check files, manifests, fields and scripts in any local repository."""
    base = confined(root, request.directory)
    if not base.is_dir():
        raise ValueError("Expected a repository directory")
    checks = [
        *request.fields,
        *[
            KeyCheck(file="package.json", keys=["scripts", s])
            for s in request.scripts
        ],
    ]
    required = set(request.required) | {c.file for c in checks}
    observed = {}
    profiles = set()
    findings = []
    evidence = []
    for name in sorted(set(MARKERS) | required):
        if not name.strip():
            raise ValueError("Empty file path")
        fields = [c.keys for c in checks if c.file == name]
        parse = (
            Path(name).suffix in {".json", ".toml"}
            and name != "package-lock.json"
        )
        if fields and Path(name).suffix not in {".json", ".toml"}:
            raise ValueError("Field checks require JSON or TOML")
        try:
            path = confined(base, name)
            state, data = _read(path, parse or bool(fields))
        except OSError:
            state, data = "unreadable", None
        except (ValueError, RecursionError):
            state, data = "invalid_or_unsafe", None
        if state == "absent" and name not in required:
            continue
        observed[name] = state
        if name in MARKERS and state in {"parsed", "present"}:
            profiles.add(MARKERS[name])
        if name == "package.json" and data:
            manager = data.get("packageManager")
            if isinstance(manager, str) and manager.split("@")[0] in {
                "pnpm",
                "npm",
                "yarn",
            }:
                profiles.add(manager.split("@")[0])
        if state not in {"parsed", "present"}:
            findings.append(
                dict(
                    file=name,
                    problem=state,
                    required=name in required,
                    action="Restore the required file from project guidance."
                    if state == "absent"
                    else "Check file location and format.",
                )
            )
            continue
        if name in required:
            evidence.append(dict(file=name, check=state))
        for keys in fields:
            node = data
            for key in keys:
                node = node.get(key) if isinstance(node, dict) else None
            script = (
                name == "package.json"
                and keys[0] == "scripts"
                and len(keys) == 2
            )
            if (
                node is None
                or node in ([], {})
                or isinstance(node, str)
                and not node.strip()
                or script
                and not isinstance(node, str)
            ):
                findings.append(
                    dict(
                        file=name,
                        keys=keys,
                        problem="missing_or_invalid",
                        required=True,
                        action="Supply the required field and recheck.",
                    )
                )
            else:
                evidence.append(dict(file=name, keys=keys, check="nonempty"))
    blocked = any(
        f["required"]
        and f["problem"]
        in {"empty", "not_file", "absent", "missing_or_invalid"}
        for f in findings
    )
    status = (
        "blocked"
        if blocked
        else "inspect"
        if findings
        else "checked"
        if required
        else "inventory"
    )
    return dict(
        status=status,
        profiles=sorted(profiles),
        observed=observed,
        findings=findings,
        evidence=evidence,
        scope="Files and metadata only. No commands executed.",
    )
