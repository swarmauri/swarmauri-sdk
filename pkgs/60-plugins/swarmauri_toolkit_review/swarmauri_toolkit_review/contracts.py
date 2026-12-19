"""Static discovery of Python public API contracts."""

import ast
from collections import Counter
from hashlib import sha256
from pathlib import Path
import re
from pydantic import BaseModel, ConfigDict, Field

DIMENSIONS = (
    "missingness",
    "correctness",
    "consistency",
    "conformance",
    "coverage",
    "freshness",
    "redundancy",
    "drift",
    "verifiability",
)


class CompileReceipt(BaseModel):
    """Caller-attested independent compilation of one initializer."""

    model_config = ConfigDict(extra="forbid", strict=True)
    sha256: str = Field(pattern="^[0-9a-f]{64}$")
    observed_at: int = Field(ge=0, le=2**53)
    passed: bool
    independent: bool


def exports(tree):
    writers = [
        n
        for n in ast.walk(tree)
        if isinstance(n, ast.Name)
        and n.id == "__all__"
        and isinstance(n.ctx, (ast.Store, ast.Del))
    ]
    if len(writers) != 1 or any(
        isinstance(n, ast.Name)
        and n.id == "__all__"
        and isinstance(n.ctx, ast.Load)
        for n in ast.walk(tree)
    ):
        return None
    for n in tree.body:
        if isinstance(n, (ast.Assign, ast.AnnAssign)) and isinstance(
            n.value, (ast.List, ast.Tuple)
        ):
            targets = n.targets if isinstance(n, ast.Assign) else [n.target]
            if any(t is writers[0] for t in targets) and all(
                isinstance(e, ast.Constant) and isinstance(e.value, str)
                for e in n.value.elts
            ):
                return Counter(e.value for e in n.value.elts)
    return None


def documented(raw, module):
    for block in re.findall(
        r"(?ms)^```(?:python|py)[ \t]*\r?\n(.*?)^```", raw.decode("utf-8-sig")
    ):
        try:
            tree = ast.parse(block)
        except SyntaxError:
            continue
        for node in ast.walk(tree):
            if (
                isinstance(node, ast.ImportFrom)
                and not node.level
                and node.module == module
            ):
                yield from (a.name for a in node.names if a.name != "*")


def _target_names(target):
    """Only direct bindings count. Attribute owners and indices are reads."""
    if isinstance(target, ast.Name):
        yield target.id
    elif isinstance(target, (ast.Tuple, ast.List)):
        for element in target.elts:
            yield from _target_names(element)
    elif isinstance(target, ast.Starred):
        yield from _target_names(target.value)


def bound_names(tree):
    """Track straight-line bindings in module order, without importing code."""
    bound = set()
    for n in tree.body:
        if isinstance(
            n, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)
        ):
            bound.add(n.name)
        elif isinstance(n, (ast.Import, ast.ImportFrom)):
            bound.update(a.asname or a.name.split(".")[0] for a in n.names)
        elif isinstance(n, ast.Delete):
            for target in n.targets:
                bound.difference_update(_target_names(target))
        elif isinstance(n, ast.Assign):
            for target in n.targets:
                bound.update(_target_names(target))
        elif isinstance(n, ast.AnnAssign) and n.value is not None:
            bound.update(_target_names(n.target))
    return bound


def audit(scan, options, init, module, readme):
    raw = scan.read(init)

    def record(dim, key, values, description, source=init, required=True):
        scan.add(dim, init + "#" + key, source, init, values, required)
        scan.rows[-1]["description"] = description

    try:
        compile(raw, init, "exec", dont_inherit=True)
    except SyntaxError:
        record("conformance", "compile", (False,), "Initializer compiles")
        return
    record("conformance", "compile", (True,), "Initializer compiles")
    receipt = options.receipts.get(init)
    if receipt is None or receipt.sha256 != sha256(raw).hexdigest():
        scan.unknown.append(init + " needs matching compile receipt")
    else:
        record(
            "verifiability",
            "compile",
            (receipt.passed, receipt.independent),
            "Independent compilation confirms success",
        )
        if options.as_of is None or options.as_of < receipt.observed_at:
            scan.unknown.append(init + " needs valid evidence clock")
        else:
            record(
                "freshness",
                "compile",
                (options.as_of - receipt.observed_at, options.max_age_seconds),
                "Compile receipt within age limit",
            )

    tree = ast.parse(raw)
    names = exports(tree)
    if names is None:
        scan.unknown.append(init + " no static __all__")
        return
    bound = bound_names(tree)
    if len(names) > 400:
        raise ValueError("Narrow export scope")
    for key, count in sorted(names.items()):
        record("redundancy", key, (count > 1, False), "Unique __all__ entry")
        record(
            "correctness",
            key,
            (key in bound, True),
            "Export has an explicit top-level binding",
            required=False,
        )
    if readme and (doc := scan.read(readme)) is not None:
        for key in sorted(set(documented(doc, module))):
            record(
                "coverage",
                key,
                (key in names,),
                "Documented import included in public API",
                readme,
                False,
            )
    if options.reference:
        prior = (Path(options.reference) / init).as_posix()
        old = scan.read(prior)
        before = exports(ast.parse(old)) if old is not None else None
        if before is None:
            scan.unknown.append(prior + " unavailable reference exports")
        else:
            for key in sorted(set(names) | set(before)):
                record(
                    "drift",
                    key,
                    (key in names, key in before),
                    "Export membership unchanged",
                    prior,
                    False,
                )


def signatures(data):
    """Fingerprint public call contracts without storing literal defaults."""
    result = {}

    def visit(body, prefix=""):
        for node in body:
            if isinstance(node, ast.ClassDef) and not node.name.startswith(
                "_"
            ):
                visit(node.body, prefix + node.name + ".")
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if node.name.startswith("_") and node.name != "__init__":
                continue
            parts = [
                type(node).__name__,
                ast.dump(node.args),
                ast.dump(node.returns) if node.returns else "",
                *(ast.dump(d) for d in node.decorator_list),
            ]
            result.setdefault(prefix + node.name, []).append(
                sha256(repr(parts).encode()).hexdigest()
            )

    visit(ast.parse(data).body)
    return result


def compare_modules(scan, reference, module):
    if not module.endswith(".py"):
        raise ValueError("Expected Python module")
    prior = (Path(reference) / module).as_posix()
    before = scan.read(prior)
    after = scan.read(module)
    if before is None or after is None:
        raise ValueError("Missing comparison input")
    left, right = signatures(before), signatures(after)
    keys = sorted(set(left) | set(right))
    if len(keys) > 400:
        raise ValueError("Narrow signature scope")
    for key in keys:
        scan.add(
            "drift",
            module + "#signature/" + key,
            prior,
            module,
            (right.get(key) == left.get(key), True),
            False,
        )
        scan.rows[-1]["description"] = "Public call signature unchanged"
