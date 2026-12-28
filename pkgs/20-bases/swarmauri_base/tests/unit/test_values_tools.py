"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import tools as contracts

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tools import ToolDefinition

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "ToolDefinition",
            "swarmauri.tool_definitions",
            ToolDefinition("lookup", "local/lookup"),
        )
    ],
)
def test_record(name, group, item):
    contract = getattr(contracts, "I" + name)
    leaf = type(item)
    assert isinstance(item, contract)
    assert not issubclass(leaf, ComponentBase)
    assert not distribution("swarmauri-base").entry_points.select(group=group)
    payload = item.to_payload()
    assert set(payload) == set(contract.__annotations__)
    assert leaf(**payload) == item == item.revised()
    with pytest.raises(ValueError):
        item.type = "other"
