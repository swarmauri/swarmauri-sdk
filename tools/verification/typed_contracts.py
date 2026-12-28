"""Validate the installed contract matrix and type-check source bindings."""

import inspect
from importlib import import_module
from importlib.metadata import distribution
import os
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory
from measurement_contracts import ROOT, check, static


def bindings():
    for line in Path(__file__).with_suffix(".tsv").read_text().splitlines():
        module, operation, package, name = line.split()
        yield "swarmauri_core." + module, operation, package, name


def validate(interface, operation, provider):
    if inspect.isabstract(provider) or interface not in provider.__mro__:
        raise TypeError(provider)
    expected = inspect.signature(getattr(interface, operation), eval_str=True)
    actual = inspect.signature(getattr(provider, operation), eval_str=True)
    if expected != actual:
        raise TypeError(
            f"{provider}.{operation} expected {expected}, received {actual}"
        )


def audit():
    check()
    seen = set()
    for module, op, pkg, name in bindings():
        interface = getattr(import_module(module), module.split(".")[-1])
        provider = getattr(import_module(pkg), name)
        validate(interface, op, provider)
        (entry,) = distribution(pkg).entry_points.select(name=name)
        if entry.load() is not provider or pkg in seen:
            raise ValueError(pkg)
        seen.add(pkg)
    print(f"Verified {len(seen)} additional contracts and entry points")


def typecheck():
    static()
    paths = [
        ROOT / "pkgs/05-specs/swarmauri_specs",
        ROOT / "pkgs/10-interfaces/swarmauri_core",
        ROOT / "pkgs/15-values/swarmauri_values",
        ROOT / "pkgs/20-bases/swarmauri_base",
    ]
    lines = []
    for module, operation, pkg, name in bindings():
        (member,) = (ROOT / "pkgs").glob("*/" + pkg)
        paths.append(member)
        interface = module.split(".")[-1]
        lines.extend(
            [
                f"from {module} import {interface} as Expected{name}",
                f"from {pkg}.{name} import {name}",
                f"provider_{name}: type[Expected{name}] = {name}",
            ]
        )
    with TemporaryDirectory() as temp:
        source = Path(temp) / "providers.py"
        source.write_text("\n".join(lines), encoding="utf-8")
        cmd = [
            sys.executable,
            "-m",
            "mypy",
            "--follow-imports=silent",
            "--disallow-any-unimported",
            "--cache-dir",
            str(Path(temp) / "cache"),
            str(source),
        ]
        env = {**os.environ, "MYPYPATH": os.pathsep.join(map(str, paths))}
        subprocess.run(cmd, env=env, check=True)
        with source.open("a", encoding="utf-8") as out:
            out.write(
                "\ninvalid: type[ExpectedVocabularyModel] = ReplayModel\n"
            )
        run = subprocess.run(cmd, env=env, capture_output=True, text=True)
        if run.returncode != 1 or "[assignment]" not in run.stdout:
            raise RuntimeError(
                "Expected incompatible substitution to fail", run.stdout
            )


if __name__ == "__main__":
    if "--static" in sys.argv:
        typecheck()
    else:
        audit()
