"""The settled value for one call, including a possible denial."""

from typing import Any, Self
from pydantic import ConfigDict
from swarmauri_core.tool_llms import IToolStepResult
from .ProposedToolCall import ProposedToolCall
from pydantic import BaseModel
from swarmauri_values._record_fields import bind_fields, identity


class ToolStepResult(IToolStepResult, BaseModel):
    """The settled value for one call, including a possible denial."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    call: ProposedToolCall
    value: Any

    def __init__(self, *args, **data):
        bind_fields(IToolStepResult, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "call": self.call.to_payload(),
            "value": self.value,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IToolStepResult, self
        ) == identity(IToolStepResult, other)

    def __hash__(self):
        return hash(identity(IToolStepResult, self))
