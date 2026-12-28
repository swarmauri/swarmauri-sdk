"""Return a result correlated with the submitted invocation."""

from typing import Any, Self

from pydantic import BaseModel, ConfigDict
from swarmauri_core.invocations import IInvocationResult

from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    payload_value,
)


class InvocationResult(IInvocationResult, BaseModel):
    """Return a result correlated with the submitted invocation."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    invocation_id: str
    value: Any

    def __init__(self, *args, **data):
        bind_fields(IInvocationResult, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "invocation_id": self.invocation_id,
            "value": payload_value(self.value),
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IInvocationResult, self
        ) == identity(IInvocationResult, other)

    def __hash__(self):
        return hash(identity(IInvocationResult, self))
