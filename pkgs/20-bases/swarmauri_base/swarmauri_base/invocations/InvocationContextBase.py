"""Carry host-established identity and task authority."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.invocations import IInvocationContext
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class InvocationContextBase(IInvocationContext, ComponentBase):
    """Carry host-established identity and task authority."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["InvocationContextBase"] = "InvocationContextBase"
    resource: Literal["InvocationContext"] = (
        ResourceTypes.INVOCATION_CONTEXT.value
    )
    actor: str
    task_id: str
    grant_id: str | None = None
    execution_id: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IInvocationContext, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "actor": self.actor,
            "task_id": self.task_id,
            "grant_id": self.grant_id,
            "execution_id": self.execution_id,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IInvocationContext, self
        ) == identity(IInvocationContext, other)

    def __hash__(self):
        return hash(identity(IInvocationContext, self))
