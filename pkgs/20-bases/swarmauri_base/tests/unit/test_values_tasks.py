import pytest

from swarmauri_base.tasks import TaskRecord

pytestmark = pytest.mark.unit


def test_tenant_and_state():
    from swarmauri_base.permissions import Permission

    task = TaskRecord(
        "t", "a", "acme", (Permission("read", "doc", "acme"),), 100
    )
    assert TaskRecord.model_validate_json(task.model_dump_json()) == task
    for change in ({"tenant": "other"}, {"status": "invalid"}):
        with pytest.raises(ValueError):
            task.revised(**change)
