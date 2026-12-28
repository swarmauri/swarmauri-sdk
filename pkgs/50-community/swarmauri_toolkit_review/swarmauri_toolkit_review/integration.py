"""Content-indexed integration checks for a persistent Review session."""

import ast
from collections import defaultdict, OrderedDict
from dataclasses import dataclass
from hashlib import sha256
from pathlib import PurePosixPath
import posixpath
import re
from threading import Lock
import tomllib

from swarmauri_core.evaluators.IEvaluator import IEvaluator


def canonical(name):
    return re.sub(r"[-_.]+", "-", name).lower()


@dataclass(frozen=True)
class Facts:
    name: str = ""
    exports: tuple = ()
    imports: tuple = ()
    sources: tuple = ()
    workspace: tuple | None = None


def _facts(path, data):
    if path.name == "pyproject.toml":
        manifest = tomllib.loads(data.decode("utf-8-sig"))
        name = manifest.get("project", {}).get("name", "")
        if not isinstance(name, str):
            raise ValueError("Invalid package name")
        uv = manifest.get("tool", {}).get("uv", {})
        ws = uv.get("workspace")
        workspace = None
        if isinstance(ws, dict):
            workspace = (
                tuple(ws.get("members", [])),
                tuple(ws.get("exclude", [])),
            )
        lines = data.decode("utf-8-sig").splitlines()
        sources = []
        for key, spec in uv.get("sources", {}).items():
            if not isinstance(spec, dict):
                raise ValueError("Unsupported source alternatives")
            if spec.get("workspace") is not True and not isinstance(
                spec.get("path"), str
            ):
                continue
            start = next(
                (
                    i
                    for i, line in enumerate(lines)
                    if line.strip() == "[tool.uv.sources]"
                ),
                0,
            )
            row = next(
                (
                    i + 1
                    for i, line in enumerate(lines)
                    if i >= start
                    and line.strip().split("=")[0].strip().strip("'\"") == key
                ),
                start + 1,
            )
            sources.append(
                (key, spec.get("path"), row, spec.get("editable") is True)
            )
        return Facts(name=name, sources=tuple(sources), workspace=workspace)
    tree = ast.parse(data)
    exports = set()
    public = None
    if path.name == "__init__.py":
        for n in tree.body:
            if isinstance(n, ast.ImportFrom) and n.level:
                exports.update(a.asname or a.name for a in n.names)
            elif isinstance(
                n, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
            ):
                exports.add(n.name)
            elif isinstance(n, ast.Assign) and any(
                isinstance(t, ast.Name) and t.id == "__all__"
                for t in n.targets
            ):
                public = set(ast.literal_eval(n.value))
    if public is not None:
        exports &= public
    imports = tuple(
        (n.module, a.name, a.asname, n.lineno)
        for n in ast.walk(tree)
        if isinstance(n, ast.ImportFrom)
        and not n.level
        and n.module
        and n.module.startswith("swarmauri_")
        for a in n.names
        if a.name != "*"
    )
    return Facts(exports=tuple(sorted(exports)), imports=imports)


_cache = OrderedDict()
_lock = Lock()


def _cached(path, data):
    key = (path.name, sha256(data).digest())
    with _lock:
        if key in _cache:
            _cache.move_to_end(key)
            return _cache[key]
    try:
        result = _facts(path, data)
    except (
        SyntaxError,
        ValueError,
        TypeError,
        AttributeError,
        RecursionError,
    ):
        result = None
    with _lock:
        _cache[key] = result
        if len(_cache) > 16384:
            _cache.popitem(last=False)
    return result


class RepositoryIndex:
    """Index live paths and reuse immutable facts by content."""

    def __init__(self, root, paths):
        self.projects = defaultdict(list)
        self.workspaces = {}
        self.sources = {}
        self.imports = {}
        self.owners = defaultdict(set)
        self.unknown = []
        exports = {}
        for file, data in paths.items():
            path = PurePosixPath(file.relative_to(root).as_posix())
            facts = _cached(path, data) if data is not None else None
            if facts is None:
                self.unknown.append(str(path))
                continue
            if facts.name:
                self.projects[canonical(facts.name)].append(path.parent)
            if facts.workspace is not None:
                self.workspaces[path.parent] = facts.workspace
            if facts.sources:
                self.sources[path] = facts.sources
            if facts.imports:
                self.imports[path] = facts.imports
            if facts.exports:
                exports[path.parent] = facts.exports
        for name, dirs in self.projects.items():
            module = name.replace("-", "_")
            if (
                not module.startswith("swarmauri_")
                or module == "swarmauri_standard"
            ):
                continue
            for directory in dirs:
                for prefix in (directory, directory / "src"):
                    for symbol in exports.get(prefix / module, ()):
                        if not symbol.startswith("_"):
                            self.owners[symbol].add(
                                (module, str(prefix / module / "__init__.py"))
                            )

    def membership(self, directory):
        for parent in (directory, *directory.parents):
            if parent not in self.workspaces:
                continue
            members, excluded = self.workspaces[parent]
            if parent == directory:
                return parent
            relative = directory.relative_to(parent)

            def matches(pattern):
                parts = PurePosixPath(pattern).parts
                return len(parts) == len(relative.parts) and relative.match(
                    pattern
                )

            if any(
                not isinstance(p, str)
                or not p
                or any(x in p for x in ("**", "{", "!", "\\"))
                for p in (*members, *excluded)
            ):
                return None
            if any(map(matches, excluded)) or not any(map(matches, members)):
                return False
            return parent
        return None


@dataclass(frozen=True)
class IntegrationReview:
    index: RepositoryIndex
    symbol: str | None = None
    consumer: str | None = None
    standalone: bool = False
    editable: tuple[str, ...] = ()


class ImportMigrationEvaluator(IEvaluator[IntegrationReview, tuple]):
    """Trace direct legacy imports to a single public standalone owner."""

    def evaluate(self, subject, **kwargs):
        index = subject.index
        leads = []
        unresolved = []
        for path, imports in index.imports.items():
            for module, symbol, alias, line in imports:
                if not module.startswith("swarmauri_standard."):
                    continue
                if subject.symbol and symbol != subject.symbol:
                    continue
                owners = index.owners.get(symbol, set())
                if len(owners) != 1:
                    unresolved.append(f"{path}:{line} {symbol}")
                    continue
                owner, evidence = next(iter(owners))
                if not subject.symbol and symbol != module.split(".")[-1]:
                    unresolved.append(f"{path}:{line} {symbol}")
                    continue
                leads.append(
                    dict(
                        path=str(path),
                        line=line,
                        kind="consumer_import",
                        observed=module + "." + symbol,
                        expected=[owner],
                        alias=alias,
                        evidence=evidence,
                    )
                )
        return leads, unresolved


class DependencyResolutionEvaluator(IEvaluator[IntegrationReview, tuple]):
    """Check uv workspace bindings and moved relative local source paths."""

    def evaluate(self, subject, **kwargs):
        index = subject.index
        leads = []
        unresolved = []
        for path, sources in index.sources.items():
            if subject.consumer and str(path) != subject.consumer:
                continue
            membership = index.membership(path.parent)
            for name, old, line, editable in sources:
                if (
                    subject.editable
                    and "*" not in subject.editable
                    and name not in subject.editable
                ):
                    continue
                targets = index.projects.get(canonical(name), [])
                if len(targets) != 1:
                    unresolved.append(f"{path}:{line} {name}")
                    continue
                target = targets[0]
                if old is None:
                    dep = index.membership(target)
                    if membership and membership == dep:
                        continue
                    if (
                        not subject.standalone
                        and membership is not False
                        and dep is not False
                        and (membership is None or dep is None)
                    ):
                        unresolved.append(f"{path}:{line} {name}")
                        continue
                else:
                    if old.startswith(("/", "~")) or ":" in old:
                        unresolved.append(f"{path}:{line} {name}")
                        continue
                    if posixpath.normpath(
                        posixpath.join(
                            str(path.parent), old.replace("\\", "/")
                        )
                    ) == str(target) and (not subject.editable or editable):
                        continue
                expected = posixpath.relpath(str(target), str(path.parent))
                leads.append(
                    dict(
                        path=str(path),
                        line=line,
                        kind="dependency_source",
                        dependency=name,
                        observed=old or "workspace",
                        expected=expected,
                        evidence=str(target / "pyproject.toml"),
                        require_editable=bool(subject.editable),
                    )
                )
        return leads, unresolved


def route(
    root, paths, focus, limit, symbol, consumer, standalone, editable=()
):
    index = RepositoryIndex(root, paths)
    request = IntegrationReview(index, symbol, consumer, standalone, editable)
    evaluator = (
        ImportMigrationEvaluator()
        if focus == "migration"
        else DependencyResolutionEvaluator()
    )
    leads, pending = evaluator.evaluate(request)
    partial = bool(index.unknown or pending or len(leads) > limit)
    confirmation = None
    if focus == "migration" and symbol and not partial and not leads:
        owners = index.owners.get(symbol, set())
        if len(owners) == 1:
            owner, export = next(iter(owners))
            uses = [
                (module, f"{path}:{line}")
                for path, imports in index.imports.items()
                for module, name, _, line in imports
                if name == symbol
            ]
            if 0 < len(uses) <= limit and all(m == owner for m, _ in uses):
                confirmation = dict(
                    check="Named direct SDK from-imports match root export",
                    symbol=symbol,
                    owner=owner,
                    export=export,
                    references=[ref for _, ref in uses],
                )
    return dict(
        confirmation=confirmation,
        files=len(paths),
        providers=len(index.projects),
        leads=leads[:limit],
        omitted=max(0, len(leads) - limit),
        unparsed=index.unknown[:limit],
        unparsed_count=len(index.unknown),
        unresolved=pending[:limit],
        unresolved_count=len(pending),
        route="review" if leads and not partial else "inspect",
        coverage="partial"
        if partial
        else "actionable"
        if leads
        else "no_action",
    )
