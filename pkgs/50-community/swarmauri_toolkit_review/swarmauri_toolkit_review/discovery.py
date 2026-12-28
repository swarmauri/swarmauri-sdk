"""Static SDK leads. Never import checkout code or infer clearance."""

import ast
import os
import stat
from copy import deepcopy
from hashlib import sha256
from threading import Lock
import tomllib
from pathlib import Path


def _files(root):
    """Never follow symlinks, junctions or other Windows reparse points."""
    with os.scandir(root) as entries:
        items = sorted(entries, key=lambda item: item.name)
    dirs = []
    for item in items:
        name = item.name
        if item.is_symlink():
            continue
        if os.name == "nt" and (
            item.stat(follow_symlinks=False).st_file_attributes
            & stat.FILE_ATTRIBUTE_REPARSE_POINT
        ):
            continue
        if item.is_dir(follow_symlinks=False):
            if not name.startswith(".") and name not in {
                "node_modules",
                "build",
                "dist",
                "__pycache__",
            }:
                dirs.append(Path(item.path))
        elif (
            name.endswith(".py") or name == "pyproject.toml"
        ) and item.is_file(follow_symlinks=False):
            yield Path(item.path)
    for folder in dirs:
        yield from _files(folder)


def _bindings(tree):
    names = set()
    dynamic = False
    for node in tree.body:
        if isinstance(
            node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            names.add(node.name)
            dynamic |= node.name == "__getattr__"
        elif isinstance(node, (ast.Import, ast.ImportFrom)):
            for alias in node.names:
                names.add(alias.asname or alias.name.split(".")[0])
                dynamic |= alias.name == "*"
        elif isinstance(node, (ast.Assign, ast.AnnAssign)):
            for target in (
                node.targets if isinstance(node, ast.Assign) else [node.target]
            ):
                if isinstance(target, ast.Name):
                    names.add(target.id)
        elif not isinstance(node, ast.Expr):
            dynamic = True
    return names, dynamic


def _constants(module, init, tree, available, parse):
    """Only trace direct reexports of plain classes with constant methods."""
    for binding in tree.body:
        if not isinstance(binding, ast.ImportFrom) or binding.level != 1:
            continue
        if not binding.module or not binding.module.isidentifier():
            continue
        source = init.parent / (binding.module + ".py")
        if source not in available or not (implementation := parse(source)):
            continue
        aliases = {a.name: a.asname or a.name for a in binding.names}
        for cls in implementation.body:
            if not isinstance(cls, ast.ClassDef) or cls.name not in aliases:
                continue
            if cls.decorator_list or cls.bases:
                continue
            provider = (module, aliases[cls.name])
            for method in cls.body:
                match method:
                    case ast.FunctionDef(
                        decorator_list=[],
                        body=[ast.Return(value=ast.Constant(value=value))],
                    ):
                        if (
                            type(value) in (int, str, bool)
                            and len(str(value)) < 128
                        ):
                            yield (provider, method.name), value


def _mismatch(lookup, ref, imports, constants, keys):
    match lookup, ref:
        case (
            ast.Call(
                func=ast.Attribute(
                    value=ast.Call(
                        func=ast.Name(id=name), args=[], keywords=[]
                    ),
                    attr=method,
                ),
                args=[],
                keywords=[],
            ),
            ast.Constant(value=value),
        ):
            expected = constants.get((imports.get(name), method))
            if (
                expected is not None
                and type(value) in (int, str, bool)
                and expected != value
            ):
                return "assertion_literal", value, expected
        case (
            ast.Subscript(value=obj, slice=ast.Constant(value=str(key))),
            ast.Name(id=name),
        ):
            field = getattr(obj, "attr", getattr(obj, "id", ""))
            valid = keys.get(imports.get(name), set())
            if (
                field.lower() in {"registry", "first_class_registry"}
                and valid
                and key not in valid
            ):
                return "assertion_key", key, sorted(valid)
    return None


def _providers(manifest):
    project = manifest.get("project", {})
    if not isinstance(project, dict):
        return
    groups = project.get("entry-points", {})
    if not isinstance(groups, dict):
        return
    for group, items in groups.items():
        if not isinstance(items, dict) or not group.startswith("swarmauri."):
            continue
        for name, target in items.items():
            if not isinstance(target, str) or ":" not in target:
                continue
            module, symbol = target.split(":", 1)
            if not module.isidentifier() or not symbol.isidentifier():
                continue
            key = f"{group}.{name}"
            yield key, module, symbol


def _consumer(path, tree, modules, keys, constants, lead):
    imports = {}
    for node in tree.body:
        if (
            isinstance(node, ast.ImportFrom)
            and not node.level
            and node.module in modules
        ):
            names, dynamic = modules[node.module]
            for alias in node.names:
                if alias.name == "*":
                    continue
                imports[alias.asname or alias.name] = (
                    node.module,
                    alias.name,
                )
                if alias.name not in names and not dynamic:
                    lead(
                        path,
                        alias.lineno,
                        "consumer_import",
                        f"{node.module}.{alias.name}",
                        sorted(
                            s
                            for m, s in keys
                            if m == node.module and s in names
                        ),
                    )
    if not (path.stem.startswith("test_") or path.stem.endswith("_test")):
        return
    for fn in ast.walk(tree):
        if not isinstance(
            fn, (ast.FunctionDef, ast.AsyncFunctionDef)
        ) or not fn.name.startswith("test_"):
            continue
        assertions = [a for a in ast.walk(fn) if isinstance(a, ast.Assert)]
        if (
            not assertions
            and imports
            and not any(
                (
                    isinstance(n, ast.Attribute)
                    and n.attr.startswith(("assert", "raises", "fail"))
                )
                or (
                    isinstance(n, ast.Call)
                    and isinstance(n.func, ast.Name)
                    and n.func.id.lstrip("_").startswith(
                        ("assert", "verify", "check")
                    )
                )
                for n in ast.walk(fn)
            )
        ):
            lead(
                path,
                fn.lineno,
                "unverified_behavior",
                fn.name,
                "Inspect for a behavioral oracle",
            )
        for assertion in assertions:
            test = assertion.test
            if (
                not isinstance(test, ast.Compare)
                or len(test.ops) != 1
                or not isinstance(test.ops[0], (ast.Is, ast.Eq))
            ):
                continue
            for lookup, ref in [
                (test.left, test.comparators[0]),
                (test.comparators[0], test.left),
            ]:
                if result := _mismatch(lookup, ref, imports, constants, keys):
                    lead(path, assertion.lineno, *result)


_lock = Lock()
_last = {}


def discover(
    root,
    limit,
    require_public=False,
    *,
    focus="discovery",
    symbol=None,
    consumer=None,
    standalone=False,
    editable=(),
):
    """Reuse only the latest analysis of an identical content snapshot."""
    fingerprint = sha256()
    paths = {}
    size = 0
    for path in _files(root):
        if focus == "dependencies" and path.name != "pyproject.toml":
            continue
        try:
            with path.open("rb") as source:
                data = source.read(2_000_001)
            if len(data) > 2_000_000:
                data = None
        except OSError:
            data = None
        size += len(data or b"")
        if size > 256_000_000:
            raise ValueError("Narrow discovery to a smaller directory")
        paths[path] = data
        fingerprint.update(sha256(os.fsencode(path)).digest())
        fingerprint.update(
            sha256(data).digest() if data is not None else b"-" * 32
        )
    if focus != "discovery":
        from .integration import route

        return route(
            root, paths, focus, limit, symbol, consumer, standalone, editable
        )
    key = (root, limit, require_public, fingerprint.digest())
    with _lock:
        if key in _last:
            return deepcopy(_last[key])
    result = _analyze(root, limit, paths, require_public)
    result["route"] = (
        "review"
        if result["leads"]
        and not result["omitted"]
        and not result["unparsed_count"]
        else "inspect"
    )
    with _lock:
        _last.clear()
        _last[key] = deepcopy(result)
    return result


def _analyze(root, limit, paths, require_public):
    findings = []
    unknown = []
    constants = {}
    modules = {}
    entries = {}
    registry = {}
    declarations = []
    contracts = {}

    def lead(file, line, kind, observed, expected):
        findings.append(
            dict(
                path=file.relative_to(root).as_posix(),
                line=line,
                kind=kind,
                observed=observed,
                expected=expected,
            )
        )

    def parse(path):
        try:
            if paths[path] is None:
                raise ValueError()
            if path.suffix == ".toml":
                return tomllib.loads(paths[path].decode("utf-8-sig"))
            return ast.parse(paths[path])
        except (SyntaxError, ValueError, RecursionError, OSError):
            unknown.append(path.relative_to(root).as_posix())
            return None

    bindings = {}
    available = set(paths)
    for path in paths:
        if path.name == "pyproject.toml":
            for key, module, symbol in _providers(parse(path) or {}):
                entries.setdefault(key, set()).add((module, symbol))
                contracts[key] = path.relative_to(root).as_posix()
                bindings.setdefault(key, []).append([])
                for base in [path.parent, path.parent / "src"]:
                    init = base / module / "__init__.py"
                    if init in available and (tree := parse(init)):
                        names, dynamic = _bindings(tree)
                        if not dynamic and symbol in names:
                            bindings[key][-1].append(
                                init.relative_to(root).as_posix()
                            )
                        constants.update(
                            _constants(module, init, tree, available, parse)
                        )
                        if module in modules:
                            names |= modules[module][0]
                            dynamic |= modules[module][1]
                        modules[module] = (names, dynamic)
                        if not dynamic and symbol not in names:
                            lead(
                                init,
                                1,
                                "entry_export",
                                sorted(names),
                                symbol,
                            )
        elif path.name == "plugin_citizenship_registry.py" and (
            tree := parse(path)
        ):
            for node in ast.walk(tree):
                if (
                    isinstance(node, (ast.Assign, ast.AnnAssign))
                    and isinstance(node.value, ast.Dict)
                    and any(
                        isinstance(t, ast.Name)
                        and t.id == "FIRST_CLASS_REGISTRY"
                        for t in (
                            node.targets
                            if isinstance(node, ast.Assign)
                            else [node.target]
                        )
                    )
                ):
                    declarations.append((path, node))
                    for key, value in zip(node.value.keys, node.value.values):
                        if (
                            isinstance(key, ast.Constant)
                            and isinstance(value, ast.Constant)
                            and isinstance(value.value, str)
                        ):
                            registry[key.value] = (path, value)
    if require_public:
        if len(declarations) != 1:
            raise ValueError("Expected one literal first-class registry")
        location, declaration = declarations[0]
        if any(
            not isinstance(k, ast.Constant) for k in declaration.value.keys
        ):
            raise ValueError("Cannot infer absent keys in dynamic registries")
        declared = {k.value for k in declaration.value.keys}
    keys = {}
    for key, options in entries.items():
        if len(options) != 1:
            continue
        provider = next(iter(options))
        keys.setdefault(provider, set()).add(key)
        if require_public and key not in declared:
            lead(
                location,
                declaration.lineno,
                "missing_mapping",
                None,
                {key: ".".join(provider)},
            )
            findings[-1]["evidence"] = contracts[key]
        if key in registry:
            path, value = registry[key]
            if value.value != ".".join(provider):
                lead(
                    path,
                    value.lineno,
                    "registry_target",
                    value.value,
                    ".".join(provider),
                )
                findings[-1].update(key=key, evidence=contracts[key])
    for path in paths:
        if path.suffix != ".py" or not (tree := parse(path)):
            continue
        _consumer(path, tree, modules, keys, constants, lead)
    confirmation = None
    if (
        require_public
        and not findings
        and not unknown
        and 0 < len(entries) <= limit
        and len(declared) == len(declaration.value.keys)
        and all(
            key in registry
            and len(bindings[key]) == 1
            and len(bindings[key][0]) == 1
            for key in entries
        )
    ):
        confirmation = dict(
            check="Static entry targets match exports and registry",
            registry=location.relative_to(root).as_posix(),
            matches=[
                dict(
                    key=key,
                    target=registry[key][1].value,
                    line=registry[key][1].lineno,
                    manifest=contracts[key],
                    export=bindings[key][0][0],
                )
                for key in sorted(entries)
            ],
        )
    return {
        "confirmation": confirmation,
        "files": len(paths),
        "providers": len(keys),
        "leads": findings[:limit],
        "omitted": max(0, len(findings) - limit),
        "unparsed": sorted(set(unknown))[:limit],
        "unparsed_count": len(set(unknown)),
        "coverage": (
            "Advisory static leads only. Confirm aliases, runtime behavior, "
            "test intent and public scope independently."
        ),
    }
