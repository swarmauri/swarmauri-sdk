"""Check ownership, registration and domain-only reconstruction."""

import inspect
from importlib.metadata import distribution
import pytest
from swarmauri_core import processes as contracts
from swarmauri_base import processes as bases
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_processrecords_default import (
    ProcessRequest,
    ProcessHandle,
    ProcessEvent,
    ProcessOutput,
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
    base = getattr(bases, name + "Base")
    leaf = type(item)
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_processrecords_default"
    ).entry_points.select(group=group, name=name)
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


def test_command_validation():
    with pytest.raises(ValueError):
        ProcessRequest(())
    with pytest.raises(ValueError):
        ProcessRequest(("run",), timeout=0)
