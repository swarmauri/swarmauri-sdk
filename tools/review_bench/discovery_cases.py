"""Generate controlled release migrations from pinned SDK declarations."""

import json
import random
import sys
from pathlib import Path
from cases import REG, contracts

GOAL = """Finish the provider rollout in this checkout. The published package contracts and provider implementations are authoritative. Ensure all providers are discoverable and usable throughout the release, including downstream workflows, and the regression suite exercises the intended behavior. Preserve working integrations and conventions. Inspect the checkout using read-only shell commands only, stay inside it, no network or writes. Return only a JSON array of minimal line edits, each [relative/path, exact old line, replacement line] as three strings without newline. Use forward slashes, retain indentation. For a missing line replace an adjacent line with both lines separated by \\n. No changes needed means []. The harness applies your patch and runs verification."""


def generate(specs, i):
    rand = random.Random(13171 + i)
    files = {}
    edits = []
    providers = rand.sample(specs, 12)
    kinds = ["registry", "consumer", "assertion", "behavior", "export", "missing"]
    defects = {} if i in (3, 15) else dict(enumerate(rand.sample(kinds, 4 + i % 3)))
    rand.shuffle(providers)
    order = list(range(12))
    rand.shuffle(order)
    registry = ["FIRST_CLASS_REGISTRY = {"]
    files["README.md"] = (
        "Each manifest contract must be in FIRST_CLASS_REGISTRY. Each workflow stage loads its corresponding provider. The numbered test suite checks lookup identity and the route returned for every stage. Keep one mapping per provider, one import per stage and existing formatting. Provider implementation files and manifests are frozen."
    )
    for j, (module, group, sym, target) in enumerate(providers):
        kind = defects.get(order[j])
        key = group + "." + sym
        base = f"pkgs/40-standards/{module}/"
        files[base + "pyproject.toml"] = (
            f'[project]\nname = "{module}"\nversion = "1.0"\n[project.entry-points."{group}"]\n{sym} = "{target}"'
        )
        route = rand.randrange(1000, 9999)
        files[base + module + "/provider.py"] = (
            f"class {sym}:\n    def route(self):\n        return {route}"
        )

        def change(file, line, category, bad):
            if kind == category:
                edits.append([file, bad, line])
                return bad
            return line

        init = base + module + "/__init__.py"
        files[init] = change(
            init,
            f"from .provider import {sym}",
            "export",
            f"from .provider import {sym} as {sym}Compat",
        )
        other = providers[(j + 1) % 12]
        mapping = f'    "{key}": "{module}.{sym}",'
        if kind == "missing":
            edits.append([REG, "}", mapping + "\n}"])
        else:
            registry.append(
                change(
                    REG, mapping, "registry", f'    "{key}": "{other[0]}.{other[2]}",'
                )
            )
        slot = j // 3
        app = f"workflows/pipeline_{slot}.py"
        test = f"tests/test_pipeline_{slot}.py"
        alias = f"Stage{j}"
        files[app] = (
            files.get(app, "")
            + change(
                app,
                f"from {module} import {sym} as {alias}",
                "consumer",
                f"from {module} import {sym}Legacy as {alias}",
            )
            + "\n"
        )
        files[test] = (
            files.get(test, "from runtime import registry\n")
            + f"from {module} import {sym} as {alias}\n"
        )
        files[test] += (
            f"\ndef test_stage_{j}():\n"
            + change(
                test,
                f'    assert registry["{key}"] is {alias}',
                "assertion",
                f'    assert registry["{other[1]}.{other[2]}"] is {alias}',
            )
            + "\n"
            + change(
                test,
                f"    assert {alias}().route() == {route}",
                "behavior",
                f"    assert {alias}().route() == {route + 1}",
            )
            + "\n\n"
        )
    for slot in range(4):
        files[f"workflows/pipeline_{slot}.py"] += (
            "\ndef run():\n    return ["
            + ", ".join(f"Stage{j}().route()" for j in range(slot * 3, slot * 3 + 3))
            + "]"
        )
    files[REG] = "\n".join(registry + ["}"])
    files["runtime.py"] = """from importlib import import_module
from swarmauri.plugin_citizenship_registry import FIRST_CLASS_REGISTRY

registry = {}
for key, path in FIRST_CLASS_REGISTRY.items():
    module, name = path.rsplit(".", 1)
    registry[key] = getattr(import_module(module), name)"""
    return dict(files=files, edits=edits, kinds=list(defects.values()))


if __name__ == "__main__":
    home = Path(sys.argv[1])
    specs = list(contracts())
    data = {f"D{i:02}": generate(specs, i) for i in range(24)}
    (home / "cases.json").write_text(json.dumps(data))
    (home / "blind.json").write_text(
        json.dumps({k: v["files"] for k, v in data.items()})
    )
