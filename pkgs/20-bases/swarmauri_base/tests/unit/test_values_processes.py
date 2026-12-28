"""Check ownership, registration and domain-only reconstruction."""

from importlib.metadata import distribution

import pytest
from swarmauri_core import processes as contracts

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.processes import (
    ProcessEvent,
    ProcessHandle,
    ProcessOutput,
    ProcessRequest,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "name,group,item",
    [
        (
            "ProcessRequest",
            "swarmauri.process_requests",
            ProcessRequest(("echo", "ok")),
        ),
        ("ProcessHandle", "swarmauri.process_handles", ProcessHandle("job")),
        (
            "ProcessEvent",
            "swarmauri.process_events",
            ProcessEvent(1, "stdout", b"ok"),
        ),
        (
            "ProcessOutput",
            "swarmauri.process_outputs",
            ProcessOutput((ProcessEvent(1, "stdout", b"ok"),), 1),
        ),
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


def test_command_validation():
    with pytest.raises(ValueError):
        ProcessRequest(())
    with pytest.raises(ValueError):
        ProcessRequest(("run",), timeout=0)
