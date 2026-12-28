"""Persist scheduling state, lifecycle intent and a driver identity."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.executions import ExecutionSnapshotBase


@ComponentBase.register_type(ExecutionSnapshotBase, "ExecutionSnapshot")
class ExecutionSnapshot(ExecutionSnapshotBase):
    """Persist scheduling state, lifecycle intent and a driver identity."""

    type: Literal["ExecutionSnapshot"] = "ExecutionSnapshot"
