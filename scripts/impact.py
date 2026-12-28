"""Report potential SDK consumers without executing package code or changing CI."""

import argparse
import ast
from collections import defaultdict, deque
from dataclasses import dataclass, field
from hashlib import sha256
from importlib.util import resolve_name
import json
from pathlib import Path, PurePosixPath
import subprocess
import tomllib

from scripts.package_ci import select_packages
from scripts.pypi_environment import ARCHIVED


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def snapshot(ref):
    catalog = tomllib.loads(git("show", f"{ref}:index.toml").decode())["packages"]
    roots = {PurePosixPath(p["path"]) for p in catalog if p["layer"] not in ARCHIVED}
    files = {}
    for row in git("ls-tree", "-rz", ref, "--", "pkgs/").split(b"\0"):
        if not row:
            continue
        info, raw = row.split(b"\t", 1)
        path = PurePosixPath(raw.decode())
        if path.suffix != ".py" or not info.startswith(b"100"):
            continue
        root = next((p for p in path.parents if p in roots), None)
        if root is None:
            continue
        member = root.relative_to("pkgs").as_posix()
        parts = list(path.relative_to(root).with_suffix("").parts)
        if len(parts) > 1 and parts[0] == "src":
            parts.pop(0)
        if parts[-1] == "__init__":
            parts.pop()
        if not parts or parts[0] in {
            "tests",
            "test",
            "examples",
            "scripts",
            "docs",
            "benchmarks",
        }:
            parts.insert(0, f"[{member}]")
        files[str(path)] = (info.split()[-1], ".".join(parts), member)
    return catalog, files


def blobs(ids):
    """Batch Git reads so unchanged files need only one parse across both trees."""
    data = git("cat-file", "--batch", data=b"".join(i + b"\n" for i in ids))
    start = 0
    for oid in ids:
        end = data.index(b"\n", start)
        size = int(data[start:end].split()[-1])
        yield oid, data[end + 1 : end + 1 + size]
        start = end + size + 2


@dataclass
class Facts:
    imports: set = field(default_factory=set)
    edges: set = field(default_factory=set)
    definitions: dict = field(default_factory=dict)
    warnings: set = field(default_factory=set)


def dotted(node):
    if isinstance(node, ast.Name):
        return node.id
    if isinstance(node, ast.Attribute):
        prefix = dotted(node.value)
        return f"{prefix}.{node.attr}" if prefix else ""
    return ""


def inspect_source(source, module, is_init, compare):
    """Index static edges and fingerprint definitions only for changed paths."""
    facts = Facts()
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError, RecursionError) as exc:
        facts.warnings.add(f"parse failed ({type(exc).__name__})")
        if compare:
            facts.definitions[module] = sha256(source).hexdigest()
        return facts

    aliases = {}
    package = module if is_init else module.rpartition(".")[0]
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for item in node.names:
                facts.imports.add(item.name)
                if item.asname:
                    aliases[item.asname] = item.name
        elif isinstance(node, ast.ImportFrom):
            try:
                origin = resolve_name("." * node.level + (node.module or ""), package)
            except ImportError:
                facts.warnings.add("unresolved relative import")
                continue
            facts.imports.add(origin)
            for item in node.names:
                if item.name == "*":
                    facts.warnings.add("wildcard import")
                    continue
                name = item.asname or item.name
                target = f"{origin}.{item.name}"
                facts.imports.add(target)
                aliases[name] = target
                facts.edges.add((target, f"{module}.{name}", "import", node.lineno))
        elif isinstance(node, ast.Call) and dotted(node.func).split(".")[-1] in {
            "import_module",
            "__import__",
        }:
            if (
                node.args
                and isinstance(node.args[0], ast.Constant)
                and isinstance(node.args[0].value, str)
            ):
                facts.imports.add(node.args[0].value)
            else:
                facts.warnings.add("dynamic import")

    classes = (ast.ClassDef,)
    functions = (ast.FunctionDef, ast.AsyncFunctionDef)
    local = {
        n.name: f"{module}.{n.name}"
        for n in tree.body
        if isinstance(n, classes + functions)
    }
    for n in tree.body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)):
            for target in n.targets if isinstance(n, ast.Assign) else [n.target]:
                if isinstance(target, ast.Name):
                    local[target.id] = f"{module}.{target.id}"

    def record(name, nodes):
        if compare:
            value = "".join(ast.dump(n, include_attributes=False) for n in nodes)
            facts.definitions[name] = sha256(
                (facts.definitions.get(name, "") + value).encode()
            ).hexdigest()

    def resolve(node, scope):
        raw = dotted(node)
        prefix, sep, suffix = raw.partition(".")
        if prefix in scope or sep:
            return scope.get(prefix, prefix) + sep + suffix
        return ""

    def scan(body, owner, scope):
        for node in body:
            refs = [node]
            bindings = scope
            if isinstance(node, functions):
                bindings = scope.copy()
                for arg in [
                    *node.args.posonlyargs,
                    *node.args.args,
                    *node.args.kwonlyargs,
                ]:
                    if annotation := resolve(arg.annotation, scope):
                        bindings[arg.arg] = annotation
            if isinstance(node, classes + functions):
                name = f"{owner}.{node.name}"
                if isinstance(node, ast.ClassDef):
                    refs = [
                        *node.bases,
                        *node.keywords,
                        *node.decorator_list,
                        *getattr(node, "type_params", []),
                    ]
                    for base in node.bases:
                        parent = resolve(base, scope)
                        if parent:
                            for method in node.body:
                                if isinstance(method, functions):
                                    facts.edges.add(
                                        (
                                            f"{parent}.{method.name}",
                                            f"{name}.{method.name}",
                                            "overrides",
                                            method.lineno,
                                        )
                                    )
                    scan(node.body, name, {**scope, "self": name, "cls": name})
                elif owner != module:
                    facts.edges.add((name, owner, "member", node.lineno))
            elif isinstance(node, (ast.Assign, ast.AnnAssign)) and isinstance(
                target := node.targets[0]
                if isinstance(node, ast.Assign)
                else node.target,
                ast.Name,
            ):
                name = f"{owner}.{target.id}"
                if owner != module:
                    facts.edges.add((name, owner, "member", node.lineno))
            else:
                name = owner
            record(name, refs)
            for root in refs:
                for ref in ast.walk(root):
                    if not isinstance(ref, (ast.Name, ast.Attribute)) or not isinstance(
                        ref.ctx, ast.Load
                    ):
                        continue
                    target = resolve(ref, bindings)
                    if target and target != name and target != owner:
                        kind = (
                            "inherits"
                            if isinstance(node, ast.ClassDef) and root in node.bases
                            else "references"
                        )
                        facts.edges.add((target, name, kind, ref.lineno))

    scan(tree.body, module, {**aliases, **local})
    return facts


def trace(seeds, graph, owners):
    """Return a shortest evidence path to each reachable package."""
    queue = deque(sorted(seeds))
    paths = {name: [] for name in queue}
    evidence = {}
    while queue:
        name = queue.popleft()
        for member in owners.get(name, ()):
            evidence.setdefault(
                member,
                {
                    "change": paths[name][0]["from"] if paths[name] else name,
                    "path": paths[name],
                },
            )
        # Prefer an actual use over a same-depth import into the same package.
        for consumer, kind, path, line in sorted(
            graph.get(name, ()), key=lambda e: (e[1] == "import", e)
        ):
            if consumer in paths:
                continue
            paths[consumer] = [
                *paths[name],
                {
                    "from": name,
                    "to": consumer,
                    "kind": kind,
                    "file": path,
                    "line": line,
                },
            ]
            queue.append(consumer)
    return evidence


def analyze(base, head):
    """Compare committed trees and trace the union of old and new reverse edges."""
    head = (
        git("rev-parse", "--verify", "--end-of-options", head + "^{commit}")
        .decode()
        .strip()
    )
    base = (
        git("rev-parse", "--verify", "--end-of-options", base + "^{commit}")
        .decode()
        .strip()
    )
    base = git("merge-base", base, head).decode().strip()
    diff = git("diff", "--name-only", "-z", "--no-renames", base, head, "--", "pkgs/")
    changed = {p.decode() for p in diff.split(b"\0") if p}
    _, old = snapshot(base)
    catalog, new = snapshot(head)
    direct = sorted(e["package_path"] for e in select_packages(catalog, diff))
    modules = {mod for _, mod, _ in [*old.values(), *new.values()]}
    initializers = {
        files[path][1]
        for files in (old, new)
        for path in changed
        if path in files and path.endswith("/__init__.py")
    }
    module_edges, symbol_edges = defaultdict(set), defaultdict(set)
    module_owners, symbol_owners = defaultdict(set), defaultdict(set)
    definitions = [{}, {}]
    warnings = defaultdict(set)
    sources = defaultdict(set)
    changed_modules = set()
    for files in (old, new):
        for path, (oid, mod, member) in files.items():
            module_owners[mod].add(member)
            sources[oid].add((path, mod, member))
            if path in changed:
                changed_modules.add(mod)
    for oid, source in blobs(sorted(sources)) if changed_modules else ():
        for path, mod, member in sorted(sources[oid]):
            facts = inspect_source(
                source, mod, path.endswith("/__init__.py"), path in changed
            )
            for warning in facts.warnings:
                warnings[warning].add(path)
            # A direct initializer edit can affect any import of a child module.
            for imported in facts.imports:
                parent = imported.rpartition(".")[0]
                while parent:
                    if parent in initializers:
                        module_edges[parent].add((mod, "initializes", path, None))
                    parent = parent.rpartition(".")[0]
            for target in facts.imports & modules:
                module_edges[target].add((mod, "imports", path, None))
            for target, consumer, kind, line in facts.edges:
                symbol_edges[target].add((consumer, kind, path, line))
                symbol_owners[consumer].add(member)
            if path in changed:
                for side, files in enumerate((old, new)):
                    if files.get(path) == (oid, mod, member):
                        definitions[side].update(facts.definitions)
                for name in facts.definitions:
                    symbol_owners[name].add(member)
    before, after = definitions
    symbols = {
        name: "added"
        if name not in before
        else "removed"
        if name not in after
        else "modified"
        for name in sorted(before.keys() | after.keys())
        if before.get(name) != after.get(name)
    }
    for name, members in module_owners.items():
        if len(members) > 1:
            warnings["ambiguous module"].add(name)
    by_module = trace(changed_modules, module_edges, module_owners)
    by_symbol = trace(symbols, symbol_edges, symbol_owners)
    active = {
        p["path"].removeprefix("pkgs/") for p in catalog if p["layer"] not in ARCHIVED
    }
    additional = sorted(((set(by_module) | set(by_symbol)) & active) - set(direct))
    return {
        "mode": "report-only",
        "base": base,
        "head": head,
        "direct": direct,
        "changed_modules": sorted(changed_modules),
        "changed_symbols": symbols,
        "modules": by_module,
        "symbols": by_symbol,
        "additional": additional,
        "module_only": sorted(set(additional) - by_symbol.keys()),
        "unmodeled_files": sorted(
            p
            for p in changed
            if p not in old and p not in new and not p.endswith((".md", ".rst"))
        ),
        "warnings": {key: sorted(values) for key, values in warnings.items()},
    }


def summary(report):
    extra = report["additional"]
    lines = [
        "## SDK blast radius (report only)",
        "",
        "Test selection is unchanged. Static estimates can miss dynamic dependencies.",
        "",
        f"- Direct packages: {len(report['direct'])}",
        f"- Changed modules: {len(report['changed_modules'])}",
        f"- Changed symbols: {len(report['changed_symbols'])}",
        f"- Additional packages: {len(extra)}",
        f"- Additional packages with module evidence: {len(set(extra) & report['modules'].keys())}",
        f"- Module-only candidates: {len(report['module_only'])}",
        f"- Additional packages with symbol evidence: {len(set(extra) & report['symbols'].keys())}",
        f"- Unmodeled files: {len(report['unmodeled_files'])}",
        f"- Analysis warnings: {sum(map(len, report['warnings'].values()))}",
        "",
    ]

    def inline(value):
        return " ".join(value.replace("`", "'").split())[:180]

    for member in extra[:25]:
        level = "symbols" if member in report["symbols"] else "modules"
        evidence = report[level][member]
        lines.append(
            f"- `{inline(member)}` via {level} from `{inline(evidence['change'])}`"
        )
    lines.append("\nSee the SDK impact JSON artifact for full paths and limitations.")
    return "\n".join(lines) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--base", required=True)
    parser.add_argument("--head", default="HEAD")
    parser.add_argument("--json", type=Path)
    parser.add_argument("--summary", type=Path)
    args = parser.parse_args()
    result = analyze(args.base, args.head)
    if args.json:
        args.json.write_text(
            json.dumps(result, indent=2, sort_keys=True) + "\n", encoding="utf-8"
        )
    if args.summary:
        with args.summary.open("a", encoding="utf-8") as stream:
            stream.write(summary(result))
    else:
        print(summary(result))


if __name__ == "__main__":
    main()
