"""Check all active SDK consumers against the current contract tree."""

import ast
import csv
import importlib
import importlib.util
import os
import re
import tomllib
from pathlib import Path

PACKAGES = Path(__file__).resolve().parents[2] / "pkgs"


def sources():
    for layer in PACKAGES.glob("[0-9][0-9]-*"):
        for root, dirs, files in os.walk(layer):
            dirs[:] = [
                d
                for d in dirs
                if not d.startswith(".")
                and d not in {"build", "dist", "__pycache__", "node_modules"}
            ]
            for filename in files:
                if filename.endswith(".py"):
                    yield Path(root) / filename


def test_core_consumer_imports(monkeypatch):
    monkeypatch.syspath_prepend(str(PACKAGES / "05-specs/swarmauri_specs"))
    monkeypatch.syspath_prepend(str(PACKAGES / "10-interfaces/swarmauri_core"))
    errors = []
    for path in sources():
        if "swarmauri_core" in path.parts:
            continue
        data = path.read_bytes()
        if b"swarmauri_core" not in data:
            continue
        for node in ast.walk(ast.parse(data, filename=str(path))):
            if (
                not isinstance(node, ast.ImportFrom)
                or not node.module
                or node.module.split(".")[0] != "swarmauri_core"
            ):
                continue
            module = importlib.import_module(node.module)
            for name in node.names:
                if name.name == "*" or hasattr(module, name.name):
                    continue
                if hasattr(module, "__path__") and importlib.util.find_spec(
                    f"{node.module}.{name.name}"
                ):
                    continue
                errors.append(f"{path}:{node.lineno} {node.module}.{name.name}")
    assert not errors


def _base_uses(tree, bases):
    names = set(bases)
    for node in ast.walk(tree):
        if isinstance(node, ast.ImportFrom):
            names.update(a.asname for a in node.names if a.name in bases and a.asname)

    def is_base(expr):
        return getattr(expr, "id", getattr(expr, "attr", None)) in names

    for node in ast.walk(tree):
        if isinstance(node, ast.Assign) and is_base(node.value):
            names.update(t.id for t in node.targets if isinstance(t, ast.Name))
        elif isinstance(node, ast.Call):
            if is_base(node.func) or any(
                k.arg == "default_factory" and is_base(k.value) for k in node.keywords
            ):
                yield node.lineno


def test_detect_base_aliases_and_factories():
    tree = ast.parse(
        """from example import ExampleBase as Alias
Alias()
Field(default_factory=Alias)
Field(default_factory=lambda: example.ExampleBase())
Factory = example.ExampleBase
Factory()
class Leaf(Alias): pass
Field(default_factory=Leaf)
"""
    )
    assert sorted(_base_uses(tree, {"ExampleBase"})) == [2, 3, 4, 6]


def test_no_direct_base_construction():
    root = PACKAGES / "20-bases/swarmauri_base/swarmauri_base"
    bases = {
        node.name
        for path in root.rglob("*.py")
        for node in ast.parse(path.read_bytes()).body
        if isinstance(node, ast.ClassDef) and node.name.endswith("Base")
    }
    assert {"ParameterBase", "TextGenerationModelBase", "PermissionPolicyBase"} <= bases
    errors = []
    for path in sources():
        if "tests" in path.parts:
            continue
        data = path.read_bytes()
        if b"Base" in data:
            tree = ast.parse(data, filename=str(path))
            errors.extend(f"{path}:{line}" for line in _base_uses(tree, bases))
    assert not errors


def _requirements(items):
    return {
        re.split(r"[^a-z0-9_]", dep.lower().replace("-", "_"), maxsplit=1)[0]
        for dep in items
    }


def test_standard_kernel_retired():
    """Cover every active layer, including demo, test and optional dependencies."""
    assert not (PACKAGES / "30-standard-kernel").exists()
    retired = "swarmauri_standard"
    for manifest in PACKAGES.glob("[0-9][0-9]-*/*/pyproject.toml"):
        metadata = tomllib.loads(manifest.read_text("utf-8-sig"))
        project = metadata.get("project", {})
        requirements = list(project.get("dependencies", []))
        for group in project.get("optional-dependencies", {}).values():
            requirements.extend(group)
        for group in metadata.get("dependency-groups", {}).values():
            requirements.extend(item for item in group if isinstance(item, str))
        assert retired not in _requirements(requirements), manifest
        assert project.get("name", "").replace("-", "_") != retired, manifest

    for path in sources():
        data = path.read_bytes()
        if retired.encode() not in data:
            continue
        for node in ast.walk(ast.parse(data, filename=str(path))):
            if isinstance(node, ast.ImportFrom):
                assert (node.module or "").split(".")[0] != retired, path
            elif isinstance(node, ast.Import):
                assert all(
                    item.name.split(".")[0] != retired for item in node.names
                ), path


def test_sdk_runtime_dependencies():
    projects = {}
    for manifest in PACKAGES.glob("[0-9][0-9]-*/*/pyproject.toml"):
        project = tomllib.loads(manifest.read_text("utf-8-sig")).get("project")
        if project and manifest.parent.name.startswith("swarmauri_"):
            projects[manifest.parent] = project
    modules = {p.name for p in projects}
    imports = {p: set() for p in projects}
    for path in sources():
        layer, member, *parts = path.relative_to(PACKAGES).parts
        package = PACKAGES / layer / member
        if package not in projects or {
            "tests",
            "docs",
            "examples",
            "scripts",
        }.intersection(parts):
            continue
        data = path.read_bytes()
        if b"swarmauri_" not in data:
            continue
        for node in ast.walk(ast.parse(data, filename=str(path))):
            if isinstance(node, ast.ImportFrom) and not node.level:
                imports[package].add((node.module or "").split(".")[0])
            elif isinstance(node, ast.Import):
                imports[package].update(a.name.split(".")[0] for a in node.names)

    errors = []
    allowed_layers = {
        "swarmauri_typing": set(),
        "swarmauri_specs": set(),
        "swarmauri_core": {"swarmauri_specs"},
        "swarmauri_values": {
            "swarmauri_typing",
            "swarmauri_specs",
            "swarmauri_core",
        },
        "swarmauri_base": {
            "swarmauri_typing",
            "swarmauri_core",
            "swarmauri_values",
        },
    }
    for package, project in projects.items():
        dependencies = _requirements(project.get("dependencies", []))
        extras = _requirements(
            dep
            for group in project.get("optional-dependencies", {}).values()
            for dep in group
        )
        required = imports[package] & modules - {package.name}
        if package.name in allowed_layers:
            references = dependencies | extras | imports[package]
            upward = (
                {
                    ref
                    for ref in references
                    if ref.startswith("swarmauri_") or ref == "swarmauri"
                }
                - allowed_layers[package.name]
                - {package.name}
            )
            if package.name in {"swarmauri_typing", "swarmauri_specs"} and dependencies:
                errors.append(
                    (package.name, "runtime dependencies", sorted(dependencies))
                )
            if upward:
                errors.append((package.name, "upward dependency", sorted(upward)))
        missing = (
            required
            - dependencies
            - {extra for extra in extras if not extra.endswith("_default")}
        )
        if missing:
            errors.append((package.name, "missing dependency", sorted(missing)))
    assert not errors


def _declarations(tree, prefix=""):
    """Use qualified paths so nested helpers cannot mask a missing class."""
    for node in ast.iter_child_nodes(tree):
        nested = prefix
        if isinstance(node, (ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            nested = f"{prefix}{node.name}."
            if isinstance(node, ast.ClassDef):
                yield prefix + node.name, node
        yield from _declarations(node, nested)


def test_foundation_contracts():
    """Require explicit review of protected paths and method removals."""
    inventory = PACKAGES.parent / "docs/migrations/foundation-contracts.csv"
    with inventory.open(encoding="utf-8", newline="") as source:
        rows = list(csv.DictReader(source))
    assert {row["decision"] for row in rows} == {"Keep", "Hold"}
    files = {}
    seen = set()
    errors = []
    for row in rows:
        path = PACKAGES.parent / row["source"]
        symbol = row["qualified_class"]
        assert (path, symbol) not in seen
        seen.add((path, symbol))
        if path not in files:
            files[path] = dict(
                _declarations(ast.parse(path.read_bytes(), filename=str(path)))
            )
        cls = files[path].get(symbol)
        if cls is None:
            errors.append((row["decision"], row["source"], symbol, "missing"))
            continue
        methods = {
            item.name
            for item in cls.body
            if isinstance(item, (ast.FunctionDef, ast.AsyncFunctionDef))
        }
        removed = set(filter(None, row["public_methods"].split(", "))) - methods
        if removed:
            errors.append((row["source"], symbol, sorted(removed)))
    assert not errors


def test_base_has_no_variant_entry_points():
    base = PACKAGES / "20-bases" / "swarmauri_base"
    project = tomllib.loads((base / "pyproject.toml").read_text("utf-8"))["project"]
    assert not any(
        group.startswith("swarmauri.") for group in project.get("entry-points", {})
    )
    for module in (base / "swarmauri_base").rglob("*.py"):
        tree = ast.parse(module.read_text("utf-8"))
        for node in ast.walk(tree):
            if isinstance(node, ast.ClassDef):
                for decorator in node.decorator_list:
                    target = (
                        decorator.func if isinstance(decorator, ast.Call) else decorator
                    )
                    assert getattr(target, "attr", None) != "register_type", module


def test_standalone_runtime_dependency_closure():
    """Protect standalone runtime imports, including indirect SDK edges."""
    roots = {
        "swarmauri_values",
        "swarmauri_typing",
        "swarmauri_signing_openbao",
        "swarmauri_provenance_c2pa",
        "swarmauri_invoker_workflow",
        "swarmauri_authoritystrategy_workload",
        "swarmauri_workflow_delegatedresearch",
        "swarmauri_invoker_tool",
        "swarmauri_workflow_statedriven",
        "swarmauri_vault_gsvault",
        "swarmauri_credentialprovider_gsvault",
        "swarmauri_credentialbroker_gsvault",
        "swarmauri_taskmanager_default",
        "swarmauri_invoker_intent",
        "swarmauri_agent_execution",
        "swarmauri_invoker_delegated",
        "swarmauri_agent_supervisor",
        "swarmauri_agent_runner",
        "swarmauri_guard_workflow",
        "swarmauri_message_answer",
        "swarmauri_workflow_documentassistant",
        "swarmauri_decisionprovider_rule",
        "swarmauri_toolkit_gsvault",
        "swarmauri_invoker_session",
        "swarmauri_permission_explicit",
        "swarmauri_pop_dpop",
        "swarmauri_invoker_event",
        "swarmauri_tool_askuser",
        "swarmauri_intentresolver_llm",
        "swarmauri_pop_cwt",
        "swarmauri_grantstore_sqlite",
        "swarmauri_runstore_sqlite",
        "swarmauri_invoker_task",
        "swarmauri_parameter_default",
        "swarmauri_toolexecutor_default",
        "swarmauri_intentresolver_rule",
        "swarmauri_core",
        "swarmauri_base",
        "swarmauri_authoritystrategy_broker",
        "swarmauri_invocationendpoint_default",
        "swarmauri_pop_wimse",
        "swarmauri_authenticator_tba",
        "swarmauri_pop_x509",
        "swarmauri_taskstore_sqlite",
        "swarmauri_invoker_direct",
        "swarmauri_execution_default",
        "swarmauri_message_question",
        "swarmauri_decisionprovider_llm",
        "swarmauri_invoker_default",
        "swarmauri_delegation_attenuating",
        "swarmauri_decisionprovider_composite",
    }
    forbidden = {
        "swarmauri_taskrecord_default",
        "swarmauri_poprecords_default",
        "swarmauri_invocationrecords_default",
        "swarmauri_standard",
        "swarmauri_decisionrecords_default",
        "swarmauri_permission_default",
        "swarmauri_executionrecords_default",
        "swarmauri_delegationrecords_default",
        "swarmauri_credentialrecords_default",
        "swarmauri_intent_default",
        "swarmauri_runcheckpoint_default",
        "swarmauri_workflowrecords_default",
    }
    # Include the original record consumers even after those requirements disappear.
    inventory = PACKAGES.parent / "docs/migrations/record-dependencies.csv"
    with inventory.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            forbidden.add(row["previous_dependency"])
            if row["disposition"] == "deferred":
                raise AssertionError(row)
    graph = {}
    for manifest in PACKAGES.glob("[0-9][0-9]-*/*/pyproject.toml"):
        project = tomllib.loads(manifest.read_text("utf-8-sig")).get("project")
        if project:
            name = project["name"].lower().replace("-", "_")
            graph[name] = _requirements(project.get("dependencies", []))
    with inventory.open(encoding="utf-8", newline="") as source:
        for row in csv.DictReader(source):
            name = row["consumer"]
            if (
                row["owner_domain"]
                in [
                    "benchmarks",
                    "billing",
                    "conversations",
                    "evaluator_results",
                    "geo_stores",
                    "image_gens",
                    "image_stores",
                    "key_providers",
                    "measurements",
                    "mre_crypto",
                    "processes",
                    "tools",
                    "transports",
                ]
                and name in graph
                and name not in forbidden
                and not name.startswith("swarmauri_demo_")
            ):
                roots.add(name)
    assert roots <= graph.keys()
    seen = set()
    pending = [(name,) for name in sorted(roots)]
    while pending:
        path = pending.pop()
        name = path[-1]
        if name in seen:
            continue
        assert name not in forbidden, " -> ".join(path)
        seen.add(name)
        pending.extend(
            path + (dep,)
            for dep in graph.get(name, ())
            if dep in graph or dep in forbidden
        )


def test_wire_declarations_stay_in_specs():
    """Portable wire declarations belong below the interface layer."""
    misplaced = []
    for layer, package in (
        ("10-interfaces", "swarmauri_core"),
        ("15-values", "swarmauri_values"),
        ("20-bases", "swarmauri_base"),
    ):
        for path in (PACKAGES / layer / package / package).rglob("*.py"):
            for node in ast.walk(ast.parse(path.read_bytes())):
                if isinstance(node, ast.ClassDef) and any(
                    ast.unparse(parent).split(".")[-1] == "TypedDict"
                    for parent in node.bases
                ):
                    misplaced.append((path, node.name))
    assert not misplaced
