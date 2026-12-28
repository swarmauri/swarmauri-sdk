"""A call correlated by the runner ID and, when available, provider ID."""

from typing import Any, Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.tool_llms import IProposedToolCall
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ProposedToolCallBase(IProposedToolCall, ComponentBase):
    """A call correlated by the runner ID and, when available, provider ID."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ProposedToolCallBase"] = "ProposedToolCallBase"
    resource: Literal["ProposedToolCall"] = (
        ResourceTypes.PROPOSED_TOOL_CALL.value
    )
    call_id: str
    name: str = Field(...)
    arguments: dict[str, Any] | str
    provider_call_id: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IProposedToolCall, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "call_id": self.call_id,
            "name": self.name,
            "arguments": self.arguments,
            "provider_call_id": self.provider_call_id,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProposedToolCall, self
        ) == identity(IProposedToolCall, other)

    def __hash__(self):
        return hash(identity(IProposedToolCall, self))
