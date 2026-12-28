import pytest

from swarmauri_base.executions import (
    ExecutionSnapshot,
)

pytestmark = pytest.mark.unit


def test_invalid_transition_status():
    with pytest.raises(ValueError):
        ExecutionSnapshot("run", "task", "driver").revised(status="invalid")
