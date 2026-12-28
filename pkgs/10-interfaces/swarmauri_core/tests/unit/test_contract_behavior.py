"""Contracts can describe data and behavior but cannot implement operations."""

import ast
import importlib
import inspect
from pathlib import Path

import pytest
import swarmauri_core

pytestmark = pytest.mark.unit
ROOT = Path(swarmauri_core.__file__).parent


def _stub(statement):
    if isinstance(statement, ast.Pass):
        return True
    if isinstance(statement, ast.Expr) and isinstance(
        statement.value, ast.Constant
    ):
        value = statement.value.value
        return isinstance(value, str) or value is Ellipsis
    if isinstance(statement, ast.Raise) and statement.exc:
        exc = statement.exc
        if isinstance(exc, ast.Call):
            exc = exc.func
        return isinstance(exc, ast.Name) and exc.id == "NotImplementedError"
    return False


def test_core_contains_no_operation_implementations_or_constructed_defaults():
    violations = []
    for path in ROOT.rglob("*.py"):
        module = path.relative_to(ROOT).as_posix()
        tree = ast.parse(path.read_text("utf-8-sig"))
        for node in ast.walk(tree):
            location = f"{module}:{getattr(node, 'lineno', 0)}"
            if isinstance(node, ast.Call):
                # Type declarations, enum members, immutable vocabulary and
                # existing import/exception plumbing are the only calls
                # in core.
                name = ast.unparse(node.func)
                if name in {
                    "TypeVar",
                    "frozenset",
                    "NotImplementedError",
                }:
                    continue
                if (module, name) not in {
                    ("axioms/__init__.py", "MappingProxyType"),
                    ("distances/IDistanceSimilarity.py", "warnings.warn"),
                }:
                    violations.append(f"{location} calls {name}")
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            for default in node.args.defaults + node.args.kw_defaults:
                if default and any(
                    isinstance(
                        x,
                        (
                            ast.Call,
                            ast.Dict,
                            ast.List,
                            ast.Set,
                            ast.DictComp,
                            ast.ListComp,
                            ast.SetComp,
                        ),
                    )
                    for x in ast.walk(default)
                ):
                    violations.append(f"{location} constructs a default")
            if not all(map(_stub, node.body)):
                violations.append(f"{location} implements {node.name}")
    assert not violations, violations


@pytest.mark.parametrize(
    "module",
    [
        "agents.IAgentConversation",
        "agents.IAgentRetrieve",
        "agents.IAgentSystemContext",
        "agents.IAgentToolkit",
        "agents.IAgentVectorStore",
        "chains.IChainStep",
        "conversations.IMaxSize",
        "conversations.ISystemContext",
        "documents.IDocument",
        "live_models.ILiveConfig",
        "live_models.ILiveEvent",
        "live_models.ILiveInput",
        "live_models.ILiveToolCall",
        "measurements.IThreshold",
        "messages.IMessage",
        "models.IModel",
        "skills.ISkill",
        "tools.IParameter",
        "vectors.IVector",
        "skills.ISkillLoader",
    ],
)
def test_capability_contract_cannot_be_constructed(module):
    contract = getattr(
        importlib.import_module("swarmauri_core." + module),
        module.split(".")[-1],
    )
    assert inspect.isabstract(contract) or getattr(
        contract, "_is_protocol", False
    )
    with pytest.raises(TypeError):
        contract()


@pytest.mark.parametrize(
    "module,names",
    [
        ("axioms", ("supported_contracts",)),
        ("crypto.types", ("validate_aes_gcm_nonce", "validate_nonempty")),
        ("image_gens.types", ("image_batch_key", "image_artifact_key")),
    ],
)
def test_helpers_are_not_reexported_by_core(module, names):
    surface = importlib.import_module("swarmauri_core." + module)
    for name in names:
        assert not hasattr(surface, name)


def test_default_behavior_belongs_to_implementations():
    from swarmauri_core.cipher_suites import ICipherSuite
    from swarmauri_core.guards.IGuard import IGuard
    from swarmauri_core.pop.ipop import IPoPVerifier
    from swarmauri_core.skills import ISkillLoader

    assert {"aevaluate", "aenforce"} <= IGuard.__abstractmethods__
    assert "lint" in ICipherSuite.__abstractmethods__
    assert {
        "load",
        "activate",
        "discover",
        "load_resource",
    } <= ISkillLoader.__abstractmethods__
    assert (
        inspect.signature(IPoPVerifier.verify_http)
        .parameters["policy"]
        .default
        is None
    )


def test_all_abc_members_are_enforced():
    violations = []
    for path in ROOT.rglob("*.py"):
        name = ".".join(path.relative_to(ROOT.parent).with_suffix("").parts)
        module = importlib.import_module(name.removesuffix(".__init__"))
        for cls in vars(module).values():
            if (
                not inspect.isclass(cls)
                or cls.__module__ != module.__name__
                or not inspect.isabstract(cls)
                or getattr(cls, "_is_protocol", False)
            ):
                continue
            for member, value in vars(cls).items():
                # Python 3.14+ generates a function for deferred annotations.
                if member in {"__annotate_func__", "__annotate__"}:
                    continue
                if isinstance(
                    value, (property, classmethod, staticmethod)
                ) or inspect.isfunction(value):
                    if member not in cls.__abstractmethods__:
                        violations.append(f"{cls.__name__}.{member}")
    assert not violations


def test_axiom_mapping_is_immutable():
    from swarmauri_core.axioms import CONTRACTS

    with pytest.raises(TypeError):
        CONTRACTS["M"] = frozenset()
    assert all(isinstance(value, frozenset) for value in CONTRACTS.values())


@pytest.mark.parametrize(
    "first", ["crypto.types", "mre_crypto.IMreCrypto", "mre_crypto"]
)
def test_mre_export_identity(first):
    import subprocess
    import sys

    subprocess.run(
        [
            sys.executable,
            "-I",
            "-c",
            f"""
import swarmauri_core.{first}
from swarmauri_core.mre_crypto import IMreCrypto
from swarmauri_core.mre_crypto.IMreCrypto import IMreCrypto as contract
assert IMreCrypto is contract
""",
        ],
        check=True,
    )


def test_reference_resolution_is_optional():
    from swarmauri_core.key_providers import (
        IKeyProvider,
        IKeyReferenceResolver,
    )

    assert not hasattr(IKeyProvider, "get_key_by_ref")
    assert not isinstance(object(), IKeyReferenceResolver)
    with pytest.raises(TypeError):
        IKeyReferenceResolver()
