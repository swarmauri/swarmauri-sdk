"""Verify shared values with only the facade and two installed model variants."""

from importlib import import_module
from importlib.metadata import distribution, entry_points
from importlib.util import find_spec

from swarmauri.interface_registry import InterfaceRegistry
from swarmauri.plugin_citizenship_registry import PluginCitizenshipRegistry
from swarmauri_base._record_factory import record_factory
from swarmauri_base.models import GenerationRequest, GenerationResult
from swarmauri_base.models.TextGenerationModelBase import TextGenerationModelBase
from swarmauri_model_replay import ReplayModel
from swarmauri_model_simulated import SimulatedModel


def verify() -> None:
    if find_spec("swarmauri_standard") is not None:
        raise RuntimeError("Use a clean environment without swarmauri_standard")
    domains = {
        "models",
        "live_models",
        "tool_llms",
        "experiments",
        "crypto",
        "signing",
        "provenance",
        "guardrails",
    }
    entries = [
        e
        for e in distribution("swarmauri-base").entry_points
        if e.module in {f"swarmauri_base.{d}" for d in domains}
    ]
    assert len(entries) == 37
    for entry in entries:
        (unique,) = entry_points(group=entry.group, name=entry.name)
        base = InterfaceRegistry.get_interface_for_resource(entry.group)
        path = PluginCitizenshipRegistry.FIRST_CLASS_REGISTRY[
            f"{entry.group}.{entry.name}"
        ]
        module, name = path.rsplit(".", 1)
        value = getattr(import_module(module), name)
        assert unique.load() is value is record_factory(base, entry.group)

    request = GenerationRequest("check", max_tokens=16)
    variants: tuple[TextGenerationModelBase, ...] = (
        SimulatedModel(),
        ReplayModel(records={"check": "fixture"}),
    )
    for model, expected in zip(variants, ("simulated", "fixture"), strict=True):
        assert isinstance(model, TextGenerationModelBase)
        result = model.generate(request)
        assert isinstance(result, GenerationResult)
        assert result.text == expected
        assert GenerationResult(**result.to_payload()) == result
    print("37 shared values and two interchangeable model variants verified.")


if __name__ == "__main__":
    verify()
