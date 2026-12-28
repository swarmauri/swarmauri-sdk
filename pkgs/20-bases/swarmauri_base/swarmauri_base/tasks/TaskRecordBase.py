"""TaskRecord validation and wire representation."""

from typing import Literal, Self
from pydantic import ConfigDict, model_validator
from swarmauri_base._record_fields import bind_fields, identity
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_core.tasks.ITaskRecord import ITaskRecord
from swarmauri_core.permissions import IPermission


@ComponentBase.register_model()
class TaskRecordBase(ITaskRecord, ComponentBase):
    """Persist the admitted authority and lifecycle intent for one task."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["TaskRecordBase"] = "TaskRecordBase"
    resource: Literal["TaskRecord"] = ResourceTypes.TASK_RECORD.value
    task_id: str
    subject: str
    tenant: str
    permissions: tuple[IPermission, ...]
    expires_at: int
    status: Literal["active", "paused", "stopped"] = "active"
    revision: int = 0
    execution_ids: tuple[str, ...] = ()

    def __init__(self, *args, **data):
        """Accept the original positional field order and named fields."""
        bind_fields(ITaskRecord, args, data)
        super().__init__(**data)

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not self.task_id or not self.subject or not self.tenant:
            raise ValueError("Task identity fields must be non-empty")
        if any(p.tenant != self.tenant for p in self.permissions):
            raise ValueError("Task permissions must belong to its tenant")
        return self

    def to_payload(self) -> dict[str, object]:
        return {
            "task_id": self.task_id,
            "subject": self.subject,
            "tenant": self.tenant,
            "permissions": tuple(p.to_payload() for p in self.permissions),
            "expires_at": self.expires_at,
            "status": self.status,
            "revision": self.revision,
            "execution_ids": self.execution_ids,
        }

    def revised(self, **changes: object) -> Self:
        fields = {k: getattr(self, k) for k in type(self).model_fields}
        return type(self)(**(fields | changes))

    def _identity(self):
        return identity(ITaskRecord, self)

    def __eq__(self, other):
        return (
            type(self) is type(other) and self._identity() == other._identity()
        )

    def __hash__(self):
        return hash(self._identity())
