"""Default TaskRecord component."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.tasks import TaskRecordBase
from swarmauri_permission_default import Permission


@ComponentBase.register_type(TaskRecordBase, "TaskRecord")
class TaskRecord(TaskRecordBase):
    """Persist the admitted authority and lifecycle intent for one task."""

    type: Literal["TaskRecord"] = "TaskRecord"
    permissions: tuple[Permission, ...]
