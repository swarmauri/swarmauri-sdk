"""Smoke checks for a clean runtime installation without SDK record plugins."""

import asyncio
import inspect
import pkgutil
from pathlib import Path
from typing import is_typeddict
from importlib import import_module
from importlib.util import find_spec

import swarmauri_base
import swarmauri_core
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.guardrails.enforcement import evaluate_all
from swarmauri_base.guardrails.GuardrailResult import GuardrailResult
from swarmauri_base.guardrails.ToolGuardrailContext import ToolGuardrailContext
from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase
from swarmauri_base.pop import CnfBinding, normalize_cnf
from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase
from swarmauri_core.guardrails import IGuardrail
from swarmauri_core.key_providers import IKeyReferenceResolver


class Binding(CnfBinding):
    """Application-supplied binding."""


class Result(GuardrailResult):
    """Application-supplied decision."""


class Context(ToolGuardrailContext):
    """Application-supplied tool context."""


class Deny(IGuardrail):
    def evaluate(self, context):
        assert isinstance(context, Context)
        return Result(False, "blocked")


class Policy(ToolExecutionPolicy):
    tool_context_type = Context


def verify_core_contracts():
    """Reject concrete runtime classes in core, including in namespace packages."""
    root = Path(swarmauri_core.__file__).parent
    seen = set()
    for source in root.rglob("*.py"):
        parts = source.relative_to(root).with_suffix("").parts
        if parts[-1] == "__init__":
            parts = parts[:-1]
        module = import_module(".".join(("swarmauri_core", *parts)))
        for cls in vars(module).values():
            if not inspect.isclass(cls) or cls.__module__ != module.__name__:
                continue
            assert (
                inspect.isabstract(cls)
                or getattr(cls, "_is_protocol", False)
                or is_typeddict(cls)
            ), f"Concrete core class: {cls!r}"
            seen.add(cls)
    assert IGuardrail in seen and IKeyReferenceResolver in seen
    print(f"Verified {len(seen)} core contracts and wire shapes")


def verify_component_bases():
    """Check registration and MRO in the isolated base-only installation."""
    seen = set()
    modules = set()
    for info in pkgutil.walk_packages(swarmauri_base.__path__, "swarmauri_base."):
        module = import_module(info.name)
        modules.add(module.__name__)
        for name, cls in vars(module).items():
            if not (
                name.endswith("Base")
                and inspect.isclass(cls)
                and cls.__module__ == info.name
                and name == cls.__name__
                and issubclass(cls, ComponentBase)
            ):
                continue
            seen.add(name)
            assert DynamicBase._registry[name]["model_cls"] is cls, name
            assert cls.__mro__.count(ComponentBase) == 1, name
            for parent in cls.__bases__:
                if parent.__module__.startswith("swarmauri_core."):
                    assert cls.__mro__.index(parent) < cls.__mro__.index(
                        ComponentBase
                    ), name
    # The Windows helper must remain discoverable even on non-Windows hosts.
    assert "swarmauri_base.storage._windows_upload" in modules
    assert {
        "ToolExecutorBase",
        "TextGenerationModelBase",
        "LiveModelBase",
        "StorageAdapterBase",
    } <= seen

    print(f"Verified registration and inheritance for {len(seen)} component bases")


from swarmauri_toolexecutor_default import ToolExecutor

class Executor(ToolExecutor):
    """Application-supplied executor."""


async def main():
    assert find_spec("swarmauri_standard") is None
    verify_core_contracts()
    verify_component_bases()
    for family in (
        "guardrailrecords",
        "processrecords",
        "compactionplan",
        "poprecords",
        "cryptorecords",
        "liveconfig",
        "livecapabilities",
        "modelcapabilities",
    ):
        assert find_spec(f"swarmauri_{family}_default") is None

    assert not issubclass(KeyProviderBase, IKeyReferenceResolver)
    binding = normalize_cnf({"jkt": "abc"}, binding_factory=Binding)
    assert type(binding) is Binding and binding.value_b64u == "abc"
    decision = evaluate_all(
        (), Context("tool.execute", tool_name="demo"), result_factory=Result
    )
    assert type(decision) is Result and not decision.allowed

    assert inspect.isabstract(ToolExecutorBase)
    executor = Executor()
    assert executor.execute(lambda: 42, {}).value == 42
    assert (await executor.aexecute(lambda: 42, {})).value == 42
    guarded = Executor(policy=Policy(guardrails=[Deny()]))
    calls = []
    assert guarded.execute(lambda: calls.append(1), {}).status == "denied"
    assert (await guarded.aexecute(lambda: calls.append(2), {})).status == "denied"
    assert not calls
    executor.close()
    guarded.close()


if __name__ == "__main__":
    asyncio.run(main())
