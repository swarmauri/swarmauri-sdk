"""Smoke checks for a clean runtime installation without SDK record plugins."""

import asyncio
import inspect
import pkgutil
from importlib import import_module
from importlib.util import find_spec

import swarmauri_base
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.DynamicBase import DynamicBase
from swarmauri_base.guardrails.GuardrailResultBase import GuardrailResultBase
from swarmauri_base.guardrails.ToolGuardrailContextBase import ToolGuardrailContextBase
from swarmauri_base.guardrails.enforcement import evaluate_all
from swarmauri_base.key_providers.KeyProviderBase import KeyProviderBase
from swarmauri_base.pop import CnfBindingBase, normalize_cnf
from swarmauri_base.tools.ToolExecutionPolicy import ToolExecutionPolicy
from swarmauri_base.tools.ToolExecutorBase import ToolExecutorBase
from swarmauri_core.guardrails import IGuardrail
from swarmauri_core.key_providers import IKeyReferenceResolver


class Binding(CnfBindingBase):
    """Application-supplied binding."""


class Result(GuardrailResultBase):
    """Application-supplied decision."""


class Context(ToolGuardrailContextBase):
    """Application-supplied tool context."""


class Deny(IGuardrail):
    def evaluate(self, context):
        assert isinstance(context, Context)
        return Result(False, "blocked")


class Policy(ToolExecutionPolicy):
    @staticmethod
    def guardrail_factory(base, group):
        assert group == "swarmauri.tool_guardrail_contexts"
        assert base is ToolGuardrailContextBase
        return Context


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
        "ModelCapabilitiesBase",
        "LiveCapabilitiesBase",
        "StorageAdapterBase",
    } <= seen

    print(f"Verified registration and inheritance for {len(seen)} component bases")


class Executor(ToolExecutorBase):
    """Application-supplied executor."""


async def main():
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

    executor = Executor()
    assert executor.execute(lambda: 42, {}).value == 42
    assert (await executor.aexecute(lambda: 42, {})).value == 42
    guarded = Executor(policy=Policy(guardrails=[Deny()]))
    calls = []
    assert guarded.execute(lambda: calls.append(1), {}).status == "denied"
    assert (await guarded.aexecute(lambda: calls.append(2), {})).status == "denied"
    assert not calls


if __name__ == "__main__":
    asyncio.run(main())
