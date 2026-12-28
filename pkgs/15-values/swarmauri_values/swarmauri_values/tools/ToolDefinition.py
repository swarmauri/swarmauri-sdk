"""Describe an addressable tool and its input and output schemas."""

from typing import Any, Self

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.tools import IToolDefinition

from swarmauri_values._record_fields import bind_fields, identity


class ToolDefinition(IToolDefinition, BaseModel):
    """Describe an addressable tool and its input and output schemas."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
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
