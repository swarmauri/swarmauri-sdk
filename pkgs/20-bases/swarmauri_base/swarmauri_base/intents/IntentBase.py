"""A missing operation means the caller must clarify before dispatch."""

from typing import Literal, Self
from pydantic import ConfigDict, model_validator
from swarmauri_core.intents import IIntent
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class IntentBase(IIntent, ComponentBase):
    """A missing operation means the caller must clarify before dispatch."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["IntentBase"] = "IntentBase"
    resource: Literal["Intent"] = ResourceTypes.INTENT.value
    operation: str | None
    question: str = ""

    def __init__(self, *args, **data):
        bind_fields(IIntent, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "operation": self.operation,
            "question": self.question,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IIntent, self
        ) == identity(IIntent, other)

    def __hash__(self):
        return hash(identity(IIntent, self))

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if bool(self.operation) == bool(self.question):
            raise ValueError(
                "Specify one operation or a clarification question"
            )
        return self
