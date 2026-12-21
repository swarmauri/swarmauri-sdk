"""Discover static contracts without executing code from the target."""

import ast
from dataclasses import asdict
from hashlib import sha256
import json
from pathlib import Path
import re

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_base.evaluators.dimensions import Assessment, Criterion
from swarmauri_core.evaluator_results import (
    EvaluationContext,
    Evidence,
    Expectation,
    SubjectRef,
)
from swarmauri_evaluator_package_readiness.PackageReadinessEvaluator import (
    confined,
)
from .repository import _unique, _reject
from .contracts import DIMENSIONS, CompileReceipt, audit, compare_modules
import tomllib


class DiscoveryRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")
    directory: str = "."
    packages: list[str] = Field(default_factory=lambda: ["."], max_length=64)
    require_typed: bool = False
    align_version: bool = False
    links: list[str] = Field(default_factory=list, max_length=64)
    candidates: list[str] = Field(default_factory=list, max_length=128)
    evaluate: bool = True
    declared_files: bool = True
    audit_api: bool = False
    modules: list[str] = Field(default_factory=list, max_length=64)
    reference: str | None = None
    receipts: dict[str, CompileReceipt] = Field(
        default_factory=dict, max_length=64
    )
    as_of: int | None = Field(default=None, ge=0, le=2**53)
    max_age_seconds: int = Field(default=86400, ge=0, le=2**53)


class Collector:
    def __init__(self, root):
        self.root = root
        self.inputs = {}
        self.rows = []
        self.unknown = []
        self.size = 0

    def read(self, name):
        if name in self.inputs:
            return self.inputs[name]
        path = confined(self.root, name)
        if not path.exists():
            data = None
        elif not path.is_file():
            raise ValueError("Expected regular file")
        else:
            with path.open("rb") as stream:
                data = stream.read(2_000_001)
            self.size += len(data)
            if len(data) > 2_000_000 or self.size > 12_000_000:
                raise ValueError("Discovery input exceeds scope")
        self.inputs[name] = data
        return data

    def add(
        self,
        dim,
        key,
        source,
        path,
        values,
        required=True,
        line=1,
        proposal=None,
    ):
        self.rows.append(
            dict(
                dimension=dim,
                key=key,
                source=source,
                path=path,
                values=values,
                required=required,
                line=line,
                proposal=proposal,
            )
        )

    def package(self, folder, options):
        base = confined(self.root, folder).relative_to(self.root)

        def path(name):
            confined(self.root / base, name)
            return (base / name).as_posix()

        seen = False
        for manifest in ("pyproject.toml", "package.json"):
            name = path(manifest)
            raw = self.read(name)
            if raw is None:
                continue
            seen = True
            text = raw.decode("utf-8-sig")
            if manifest == "package.json":
                node = json.loads(
                    text, object_pairs_hook=_unique, parse_constant=_reject
                )
                lock = path("package-lock.json")
                data = self.read(lock)
                if data is not None:
                    root = json.loads(
                        data.decode("utf-8-sig"),
                        object_pairs_hook=_unique,
                        parse_constant=_reject,
                    )["packages"][""]
                    if not isinstance(node, dict) or not isinstance(
                        root, dict
                    ):
                        raise ValueError("Expected npm metadata objects")
                    groups = (
                        "dependencies",
                        "devDependencies",
                        "optionalDependencies",
                        "peerDependencies",
                    )
                    for field in groups:
                        for obj in (node, root):
                            entries = obj.get(field, {})
                            if not isinstance(entries, dict) or any(
                                not key.strip() or not isinstance(spec, str)
                                for key, spec in entries.items()
                            ):
                                raise ValueError("Invalid dependency map")
                    for field in ("name", "version", *groups):
                        if field not in ("name", "version"):
                            left = node.get(field, {})
                            right = root.get(field, {})
                            for package in sorted(left.keys() | right.keys()):
                                # Omit private specs.
                                self.add(
                                    "consistency",
                                    f"{lock}#{field}/{package}",
                                    name,
                                    lock,
                                    (
                                        left.get(package)
                                        == right.get(package),
                                        True,
                                    ),
                                )
                            continue
                        if field in node or field in root:
                            # Record equality only, without dependency values.
                            self.add(
                                "consistency",
                                lock + "#" + field,
                                name,
                                lock,
                                (node.get(field) == root.get(field), True),
                            )
                continue
            project = tomllib.loads(text).get("project", {})
            readme = None
            for key in ("readme", "license") if options.declared_files else ():
                field = project.get(key)
                if isinstance(field, dict):
                    field = field.get("file")
                elif key == "license":
                    continue
                if field:
                    target = path(field)
                    if key == "readme":
                        readme = target
                    self.add(
                        "missingness",
                        name + "#" + key,
                        name,
                        target,
                        (self.read(target) is not None,),
                    )
            module = re.sub(r"[-.]+", "_", project.get("name", ""))
            if not module.isidentifier():
                self.unknown.append(name + " import root")
                continue
            choices = [
                path(prefix + module + "/__init__.py")
                for prefix in ("", "src/")
            ]
            hits = [f for f in choices if self.read(f) is not None]
            if len(hits) != 1:
                self.add(
                    "coverage", name + "#import", name, name, (False,), False
                )
                self.unknown.append(name + " import root")
                continue
            init = hits[0]
            if options.audit_api:
                audit(self, options, init, module, readme)
            if "Typing :: Typed" in project.get("classifiers", []):
                marker = Path(init).with_name("py.typed").as_posix()
                present = self.read(marker) is not None
                self.add(
                    "missingness",
                    marker,
                    name,
                    marker,
                    (present,),
                    options.require_typed,
                    proposal=None if present else "",
                )
            tree = ast.parse(self.read(init))
            self.add("coverage", init + "#parsed", name, init, (True,))
            assigns = [
                n
                for n in tree.body
                if isinstance(n, (ast.Assign, ast.AnnAssign))
                and any(
                    isinstance(t, ast.Name) and t.id == "__version__"
                    for t in (
                        n.targets if isinstance(n, ast.Assign) else [n.target]
                    )
                )
            ]
            if assigns:
                expected = project.get("version")
                value = assigns[0].value
                if (
                    len(assigns) != 1
                    or not isinstance(expected, str)
                    or not isinstance(value, ast.Constant)
                    or not isinstance(value.value, str)
                ):
                    self.unknown.append(init + " dynamic version")
                    continue
                self.add(
                    "consistency",
                    init,
                    name,
                    init,
                    (value.value, expected),
                    options.align_version,
                    assigns[0].lineno,
                    expected if value.value != expected else None,
                )

        if not seen:
            self.unknown.append(folder + " no supported manifest")

    def docs(self, options):
        if not options.links:
            return
        text = (self.read("README.md") or b"").decode("utf-8-sig")
        for link in sorted(set(options.links)):
            token = "](" + link + ")"
            if token not in text:
                self.unknown.append("README.md link " + link)
                continue
            present = self.read(link) is not None
            candidates = {
                p
                for p in options.candidates
                if Path(p).name == Path(link).name and self.read(p) is not None
            }
            self.add(
                "missingness",
                link,
                "README.md",
                link,
                (present,),
                True,
                text[: text.index(token)].count("\n") + 1,
                next(iter(candidates))
                if not present and len(candidates) == 1
                else None,
            )

    def result(self, options):
        hashes = {
            name: None if raw is None else sha256(raw).hexdigest()
            for name, raw in self.inputs.items()
        }
        policy = options.model_dump() if options.audit_api else None
        revision = sha256(
            json.dumps(
                [hashes, policy] if policy else hashes, sort_keys=True
            ).encode()
        ).hexdigest()
        details = dict(
            revision=revision,
            observations=self.rows,
            unknown=self.unknown,
            files=hashes,
            status="inspect",
        )
        if options.audit_api:
            counts = {d: 0 for d in DIMENSIONS}
            for row in self.rows:
                counts[row["dimension"]] += 1
            details["expectation_counts"] = counts
            details["unmeasured"] = [d for d, n in counts.items() if not n]
            details["audit_policy"] = options.model_dump(
                include={"reference", "as_of", "max_age_seconds", "receipts"}
            )
        if not self.rows or not options.evaluate:
            return details
        from swarmauri_evaluator_composite import CompositeEvaluator, Profile

        context = EvaluationContext(
            SubjectRef("repository", options.directory, revision),
            json.dumps(sorted(options.packages)),
            f"api-v1:{options.max_age_seconds}:{options.reference}"
            if options.audit_api
            else "static-v1",
            revision,
        )
        criteria = []
        for r in self.rows:
            evidence = Evidence(
                r["path"],
                revision,
                "caller compile receipt"
                if r["dimension"] in {"verifiability", "freshness"}
                else "static",
                "observed",
                digest=hashes[r["path"]] or revision,
            )
            expectation = Expectation(
                r["key"],
                r.get("description")
                or (
                    "Declared file present"
                    if r["dimension"] == "missingness"
                    else "Match declared metadata"
                ),
                r["source"],
                r["required"],
                "policy" if r["required"] else "suggestion",
            )
            criteria.append(
                Criterion(r["dimension"], expectation, evidence, r["values"])
            )
        assessment = Assessment(context, tuple(criteria))
        profile = Profile(CompositeEvaluator().evaluate(assessment))
        details.update(
            snapshot=None if self.unknown else asdict(assessment),
            quality=profile.vector(),
            measurements=profile.report.measurements,
            actions=[asdict(f) for f in profile.actions()],
            status="inspect" if self.unknown else profile.report.verdict,
        )
        return details


def discover_quality(root: Path, request: DiscoveryRequest):
    """Discover package contracts and collect static evidence."""
    folder = confined(root, request.directory)
    if not folder.is_dir():
        raise ValueError("Expected a repository")
    scan = Collector(folder)
    if request.modules:
        if not request.audit_api or not request.reference:
            raise ValueError(
                "Module comparison requires audit_api and reference"
            )
        for module in sorted(set(request.modules)):
            try:
                compare_modules(scan, request.reference, module)
            except (ValueError, OSError, SyntaxError, RecursionError):
                scan.unknown.append(
                    module + " incomplete signature inspection"
                )
    for name in sorted(set(request.packages)):
        try:
            scan.package(name, request)
        except (
            OSError,
            SyntaxError,
            ValueError,
            TypeError,
            AttributeError,
            RecursionError,
            KeyError,
        ):
            scan.unknown.append(name + " incomplete package inspection")
    try:
        scan.docs(request)
    except (OSError, ValueError):
        scan.unknown.append("incomplete link inspection")
    return scan.result(request)
