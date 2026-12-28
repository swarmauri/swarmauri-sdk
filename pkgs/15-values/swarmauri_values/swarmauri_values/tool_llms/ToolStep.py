"""A model response and the original items needed to continue."""

from typing import Any, Self
from pydantic import ConfigDict, Field
from swarmauri_core.tool_llms import IToolStep
from .ProposedToolCall import ProposedToolCall
from pydantic import BaseModel
from swarmauri_values._record_fields import bind_fields, identity


class ToolStep(IToolStep, BaseModel):
    """A model response and the original items needed to continue."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    items: list[dict[str, Any]]
    calls: list[ProposedToolCall] = Field(default_factory=list)
    content: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IToolStep, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "items": self.items,
            "calls": [item.to_payload() for item in self.calls],
            "content": self.content,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IToolStep, self
        ) == identity(IToolStep, other)

    def __hash__(self):
        return hash(identity(IToolStep, self))
