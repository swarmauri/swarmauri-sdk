"""Describe an addressable tool and its input and output schemas."""

from typing import Any, Literal, Self
from pydantic import ConfigDict, Field
from swarmauri_core.tools import IToolDefinition
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ToolDefinitionBase(IToolDefinition, ComponentBase):
    """Describe an addressable tool and its input and output schemas."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ToolDefinitionBase"] = "ToolDefinitionBase"
    resource: Literal["ToolDefinition"] = ResourceTypes.TOOL_DEFINITION.value
    name: str = Field(...)
    reference: str
    description: str = ""
    input_schema: dict[str, Any] = Field(
        default_factory=lambda: {"type": "object", "properties": {}}
    )
    output_schema: dict[str, Any] | None = None

    def __init__(self, *args, **data):
        bind_fields(IToolDefinition, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "name": self.name,
            "reference": self.reference,
            "description": self.description,
            "input_schema": self.input_schema,
            "output_schema": self.output_schema,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IToolDefinition, self
        ) == identity(IToolDefinition, other)

    def __hash__(self):
        return hash(identity(IToolDefinition, self))
