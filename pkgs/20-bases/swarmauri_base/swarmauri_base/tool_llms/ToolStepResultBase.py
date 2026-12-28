"""The settled value for one call, including a possible denial."""

from typing import Any, Literal, Self
from pydantic import ConfigDict
from swarmauri_core.tool_llms import IToolStepResult, IProposedToolCall
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ToolStepResultBase(IToolStepResult, ComponentBase):
    """The settled value for one call, including a possible denial."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ToolStepResultBase"] = "ToolStepResultBase"
    resource: Literal["ToolStepResult"] = ResourceTypes.TOOL_STEP_RESULT.value
    call: IProposedToolCall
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
