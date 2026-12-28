"""Inventory standalone SDK measurements without importing optional dependencies."""

import ast
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]


def inventory():
    for member in sorted((ROOT / "pkgs").glob("*/swarmauri_measurement_*")):
        for path in sorted((member / member.name).glob("*.py")):
            for cls in ast.parse(path.read_text(encoding="utf-8-sig")).body:
                if not isinstance(cls, ast.ClassDef) or not cls.name.endswith(
                    "Measurement"
                ):
                    continue
                parents = [ast.unparse(b) for b in cls.bases]
                method = next(
                    (
                        m
                        for m in cls.body
                        if getattr(m, "name", "") == "evaluate"
                    ),
                    None,
                )
                yield member, cls.name, parents, method


def check():
    """Require the exact named signature, including defaults and keyword names."""
    from importlib import import_module
    from inspect import isabstract, signature
    from swarmauri_core.measurements import contracts

    seen = set()
    for member, name, parents, _ in inventory():
        component = getattr(import_module(f"{member.name}.{name}"), name)
        (interface,) = [
            c for c in component.__mro__ if c.__module__ == contracts.__name__
        ]
        if isabstract(component) or signature(
            component.evaluate, eval_str=True
        ) != signature(interface.evaluate, eval_str=True):
            raise TypeError(f"{component} violates {interface.__name__}")
        seen.add(member.name)
    expected = {
        p.parent.name
        for p in (ROOT / "pkgs").glob(
            "*/swarmauri_measurement_*/pyproject.toml"
        )
    }
    if seen != expected:
        raise ValueError(sorted(expected ^ seen))
    print(f"Checked {len(seen)} measurement providers")


def static():
    """Check actual provider assignability with mypy, independent of optional stubs."""
    import os
    import sys
    import subprocess
    from tempfile import TemporaryDirectory

    lines = ["from swarmauri_core.measurements import contracts"]
    paths = [
        ROOT / "pkgs/05-specs/swarmauri_specs",
        ROOT / "pkgs/10-interfaces/swarmauri_core",
        ROOT / "pkgs/15-values/swarmauri_values",
        ROOT / "pkgs/20-bases/swarmauri_base",
    ]
    for member, name, parents, _ in inventory():
        paths.append(member)
        (base,) = [p for p in parents if p.endswith("MeasurementBase")]
        lines.extend(
            [
                f"from {member.name}.{name} import {name}",
                f"check_{name}: type[contracts.I{base.removesuffix('Base')}] = {name}",
            ]
        )
    with TemporaryDirectory() as temp:
        source = Path(temp) / "assignments.py"
        source.write_text("\n".join(lines), encoding="utf-8")
        subprocess.run(
            [
                sys.executable,
                "-m",
                "mypy",
                "--follow-imports=silent",
                "--disallow-any-unimported",
                "--cache-dir",
                str(Path(temp) / "cache"),
                str(source),
            ],
            check=True,
            env={**os.environ, "MYPYPATH": os.pathsep.join(map(str, paths))},
        )


if __name__ == "__main__":
    import sys

    if "--static" in sys.argv:
        static()
    else:
        check()
