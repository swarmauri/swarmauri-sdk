"""Build an isolated challenge set from pinned public SDK contracts."""

import json
import subprocess
import tomllib
import random
import sys
import hashlib
from pathlib import Path

BASE = "fc17b6c04ce41983dd2145920f811e60bb035391"
REG = "pkgs/80-facades/swarmauri/swarmauri/plugin_citizenship_registry.py"
NAMES = """agent_compacting agent_execution agent_package_maintenance agent_supervisor agent_texttospeech
decisionprovider_composite decisionprovider_llm decisionprovider_rule
intentresolver_rule intentresolver_llm invoker_delegated invoker_direct invoker_event invoker_intent
invoker_session invoker_task invoker_tool invoker_workflow skill_agent_coordination skill_delegation
skill_execution_monitoring skill_human_interaction skill_replanning skill_task_management""".split()


def git(path):
    return subprocess.check_output(["git", "show", BASE + ":" + path]).decode()


def contracts():
    registry = git(REG)
    for suffix in NAMES:
        name = "swarmauri_" + suffix
        project = tomllib.loads(git("pkgs/40-standards/" + name + "/pyproject.toml"))[
            "project"
        ]
        for group, entries in project["entry-points"].items():
            for symbol, target in entries.items():
                if (
                    group + "." + symbol in registry
                    and target.replace(":", ".") in registry
                    and target == name + ":" + symbol
                ):
                    yield name, group, symbol, target
                    break
            else:
                continue
            break
        else:
            raise ValueError(name)


def make(out):
    records = []
    rng = random.Random(51457)
    specs = list(contracts())
    # Mutations of reduced SDK integration contracts, not historical bugs.
    changes = [
        [],
        ["registry", "client"],
        ["entry", "registry"],
        ["entry"],
        ["client"],
        ["registry"],
        ["member", "index"],
        ["source"],
        ["member", "source"],
        [],
        ["index"],
        ["index", "source"],
        ["export"],
        ["client", "export"],
        [],
        ["entry", "export"],
        ["entry", "client"],
        ["registry", "export"],
        ["test", "client"],
        ["test"],
        ["test", "source"],
        ["test", "index"],
        ["test", "member"],
        [],
    ]
    rng.shuffle(changes)
    for i, (name, group, sym, target) in enumerate(specs):
        peer, _, alt, alt_target = specs[(i + 7) % 24]
        key = group + "." + sym
        member = "40-standards/" + name
        path = "pkgs/" + member

        def pick(k, good, bad):
            return bad if k in changes[i] else good

        vals = dict(
            entry=pick("entry", target, peer + ":" + sym),
            registry=pick("registry", target.replace(":", "."), name + "." + alt),
            member=pick("member", member, "50-community/" + name),
            source=pick("source", True, False),
            index=pick("index", path, "pkgs/40-standards/" + peer),
            export=pick("export", sym, alt),
            client=pick("client", sym, alt),
            test=pick("test", key, group + "." + alt),
        )
        files = {
            path
            + "/pyproject.toml": f'[project]\nname = "{name}"\nversion = "0.1.0"\n[project.entry-points."{group}"]\n{sym} = "{vals["entry"]}"',
            REG: f'class Registry:\n    FIRST_CLASS_REGISTRY: dict = {{\n        "{key}": "{vals["registry"]}",\n    }}',
            "pkgs/pyproject.toml": f'[tool.uv.workspace]\nmembers = ["{vals["member"]}"]\n[tool.uv.sources]\n{name} = {{ workspace = {str(vals["source"]).lower()} }}',
            "index.toml": f'[[packages]]\nname = "{name}"\npath = "{vals["index"]}"',
            path + "/" + name + "/__init__.py": f"from .{sym} import {vals['export']}",
            path + "/" + name + "/" + sym + ".py": f"class {sym}:\n    pass",
            "consumer.py": f"from {name} import {vals['client']}\nprovider = {sym}",
            path
            + "/tests/test_registration.py": f'from {name} import {sym}\n\ndef test_registration(registry):\n    assert registry["{vals["test"]}"] is {sym}',
            path + "/README.md": "# " + name,
            path + "/NOTICE": "Example package",
            path + "/LICENSE": "Apache-2.0",
        }
        records.append(
            dict(
                id=f"T{i + 1:02}",
                package=path,
                public={key: target},
                files=files,
                values=vals,
            )
        )
    for i in range(6):
        rows = [{"id": j, "owner": f"x{j}", "tests": 0} for j in range(3)]
        for row in rows[: i % 3]:
            row.pop("owner")
        if i >= 3:
            for row in rows:
                row["tests"] = None
        records.append(
            dict(
                id=f"D{i + 1}",
                fields=["id", "owner", "tests"],
                rows=rows,
                baseline={"id": 0, "owner": 1 / 3, "tests": 0},
            )
        )
    for i in range(6):
        records.append(
            dict(
                id=f"W{i + 1}",
                requirements=["build", "acceptance"],
                supplied={
                    "build": "log.txt",
                    **({"acceptance": "proof.txt"} if i % 2 else {}),
                },
                files={
                    "log.txt": "build exit 0" if i < 4 else "build exit 1",
                    **(
                        {"proof.txt": "acceptance exit 0" if i == 1 else "skipped"}
                        if i in (1, 3)
                        else {}
                    ),
                },
            )
        )
    out.mkdir(exist_ok=True, parents=True)
    data = json.dumps(records, sort_keys=True, indent=2)
    (out / "cases.json").write_text(data, encoding="utf-8")
    (out / "review.json").write_text(
        json.dumps(
            [
                {k: v for k, v in r.items() if k != "files"}
                if r["id"].startswith("T")
                else r
                for r in records
            ],
            indent=1,
        ),
        encoding="utf-8",
    )
    print(hashlib.sha256(data.encode()).hexdigest())


if __name__ == "__main__":
    make(Path(sys.argv[1]))
