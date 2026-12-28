"""Check record boundaries, registration and immutable wire round trips."""

from importlib.metadata import distribution
from pathlib import Path
import runpy
import pytest
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tasks import TaskRecordBase
from swarmauri_core.tasks import ITaskRecord
from swarmauri_taskrecord_default import TaskRecord, __version__

pytestmark = pytest.mark.unit


@pytest.mark.parametrize(
    "leaf,base,contract,group",
    [
        (TaskRecord, TaskRecordBase, ITaskRecord, "swarmauri.task_records"),
    ],
)
def test_component_contract(leaf, base, contract, group):
    assert base.__bases__ == (contract, ComponentBase)
    assert leaf.__bases__ == (base,)
    installed = distribution("swarmauri_taskrecord_default")
    assert installed.version == __version__
    (entry,) = installed.entry_points.select(group=group, name=leaf.__name__)
    assert entry.load() is leaf


@pytest.mark.parametrize("example", ["quick_start", "usage"])
def test_example(example):
    runpy.run_path(
        str(Path(__file__).parents[2] / "docs" / "readme" / f"{example}.py")
    )


def test_tenant_and_state():
    from swarmauri_permission_default import Permission

    task = TaskRecord(
        "t", "a", "acme", (Permission("read", "doc", "acme"),), 100
    )
    assert TaskRecord.model_validate_json(task.model_dump_json()) == task
    for change in ({"tenant": "other"}, {"status": "invalid"}):
        with pytest.raises(ValueError):
            task.revised(**change)
