"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import tool_llms as contracts
from swarmauri_base import tool_llms as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_toolstep_default import (
    ProposedToolCall,
    ToolStep,
    ToolStepResult,
)


pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "ProposedToolCall",
            "swarmauri.proposed_tool_calls",
            ProposedToolCall("call", "lookup", {"id": 1}),
        ),
        (
            "ToolStep",
            "swarmauri.tool_steps",
            ToolStep([], [ProposedToolCall("call", "lookup", {"id": 1})]),
        ),
        (
            "ToolStepResult",
            "swarmauri.tool_step_results",
            ToolStepResult(
                ProposedToolCall("call", "lookup", {"id": 1}), "found"
            ),
        ),
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    base = getattr(bases, name + "Base")
    leaf = type(item)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution("swarmauri_toolstep_default").entry_points.select(
        group=group, name=name
    )
    assert entry.load() is leaf
    registration = ComponentBase._registry[base.__name__]
    assert registration["model_cls"] is base
    assert registration["subtypes"][name] is leaf
    assert item.resource == item.type == name
    payload = item.to_payload()
    assert set(payload) == set(contract.__annotations__)
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"


def test_contract_exposes_provider_items_and_correlated_result():
    call = ProposedToolCall("runner-id", "echo", {"value": 1}, "provider-id")
    item = {"role": "model", "parts": [{"thoughtSignature": "opaque"}]}
    step = ToolStep([item], [call])
    result = ToolStepResult(step.calls[0], {"status": "denied"})
    assert step.items == [item]
    assert result.call.provider_call_id == "provider-id"
