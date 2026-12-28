"""Verify record ownership, registration, and public payloads."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import inspect

import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_core.executions import (
    IExecutionCapabilities,
    IExecutionSnapshot,
    IDriverStep,
)
from swarmauri_base.executions import (
    ExecutionCapabilitiesBase,
    ExecutionSnapshotBase,
    DriverStepBase,
)
from swarmauri_executionrecords_default import (
    ExecutionCapabilities,
    ExecutionSnapshot,
    DriverStep,
)

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (
            ExecutionCapabilities,
            ExecutionCapabilitiesBase,
            IExecutionCapabilities,
            "swarmauri.execution_capabilities",
        ),
        (
            ExecutionSnapshot,
            ExecutionSnapshotBase,
            IExecutionSnapshot,
            "swarmauri.execution_snapshots",
        ),
        (DriverStep, DriverStepBase, IDriverStep, "swarmauri.driver_steps"),
    ],
)
def test_ownership(leaf, base, contract, group):
    assert inspect.isabstract(contract)
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    (entry,) = distribution(
        "swarmauri_executionrecords_default"
    ).entry_points.select(group=group, name=leaf.__name__)
    assert entry.load() is leaf


@pytest.mark.parametrize("name", ["quick_start", "usage"])
def test_examples(name):
    item = runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / (name + ".py"))
    )["item"]
    assert item == item.revised()
    assert "type" not in item.to_payload()
    with pytest.raises(ValueError):
        item.type = "changed"


def test_invalid_transition_status():
    with pytest.raises(ValueError):
        ExecutionSnapshot("run", "task", "driver").revised(status="invalid")
