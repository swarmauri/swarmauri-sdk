"""Guardrail contract, value compatibility and registration tests."""

from importlib.metadata import distribution
import inspect
import json
import pytest
from swarmauri_core import guardrails as contracts
from swarmauri_base import guardrails as bases
from swarmauri_base.ComponentBase import ComponentBase
import swarmauri_guardrailrecords_default as records

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,sample",
    [
        ("GuardrailContext", "swarmauri.guardrail_contexts", ("read",)),
        ("GuardrailResult", "swarmauri.guardrail_results", (False, "denied")),
        (
            "AgentGuardrailContext",
            "swarmauri.agent_guardrail_contexts",
            ("agent.step", dict(iteration=2, run_id="r", elapsed_seconds=1.5)),
        ),
        (
            "ToolGuardrailContext",
            "swarmauri.tool_guardrail_contexts",
            ("tool.execute", dict(tool_name="lookup", call_id="c")),
        ),
        (
            "ModelGuardrailContext",
            "swarmauri.model_guardrail_contexts",
            ("model.run", dict(model_name="m")),
        ),
        (
            "ModelProviderGuardrailContext",
            "swarmauri.model_provider_guardrail_contexts",
            (
                "provider.prepare_connection",
                dict(provider_name="p", capability="chat"),
            ),
        ),
        (
            "PipelineGuardrailContext",
            "swarmauri.pipeline_guardrail_contexts",
            ("pipeline.execute", dict(pipeline_id="p", task_count=3)),
        ),
        (
            "WorkflowGuardrailContext",
            "swarmauri.workflow_guardrail_contexts",
            ("workflow.step", dict(execution_id="e", driver="d", revision=2)),
        ),
    ],
)
def test_record(name, group, sample):
    interface = getattr(contracts, "I" + name)
    base = getattr(bases, name + "Base")
    leaf = getattr(records, name)
    specialized = (
        issubclass(interface, contracts.IGuardrailContext)
        and interface is not contracts.IGuardrailContext
    )
    assert inspect.isabstract(interface)
    assert base.__bases__ == (
        interface,
        bases.GuardrailContextBase if specialized else ComponentBase,
    )
    assert leaf.__bases__ == (base,)
    assert leaf.__mro__.count(ComponentBase) == 1
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is leaf
    (entry,) = distribution(
        "swarmauri_guardrailrecords_default"
    ).entry_points.select(group=group, name=name)
    assert entry.load() is leaf
    item = leaf(sample[0], **sample[1]) if specialized else leaf(*sample)
    assert item.type == item.resource == name
    payload = item.to_payload()
    expected = set(interface.__annotations__)
    if specialized:
        expected.update(contracts.IGuardrailContext.__annotations__)
    assert set(payload) == expected
    assert leaf(**json.loads(json.dumps(payload))) == item
    assert item.revised() == item
    with pytest.raises(ValueError):
        item.type = "other"


def test_strict_decisions_and_operation():
    assert records.GuardrailResult(True)
    assert not records.GuardrailResult(False, "denied")
    for bad in ("false", 1, None):
        with pytest.raises(TypeError):
            records.GuardrailResult(bad)
    with pytest.raises(ValueError):
        records.GuardrailContext(" ")
    with pytest.raises(TypeError):
        records.GuardrailContext("read", metadata=[])
    with pytest.raises(TypeError):
        records.ToolGuardrailContext("tool.execute", None, None, {}, "extra")


def test_authoritative_metadata_and_output_check():
    data = {"tool_name": "untrusted", "call_id": "spoofed"}
    tool = records.ToolGuardrailContext(
        "tool.execute", tool_name="actual", metadata=data
    )
    assert tool.metadata == {"tool_name": "actual", "call_id": None}
    assert data["tool_name"] == "untrusted"
    assert tool.revised(output="result").tool_name == "actual"
    assert tool.output is None
    agent = records.AgentGuardrailContext(
        "step", iteration=2, metadata={"iteration": 1}
    )
    assert agent.metadata["iteration"] == 2
    assert agent.revised(iteration=3).metadata["iteration"] == 3
    model = records.ModelGuardrailContext(
        "chat", model_name="m", metadata={"model": "other"}
    )
    assert model.metadata["model"] == "m"
