"""Description of how a payload or artifact should be verified."""

from typing import Literal, Self
from typing import Mapping
from swarmauri_core.signing.intent import Mode, Format
from pydantic import ConfigDict, Field
from swarmauri_core.signing import IVerifyIntent
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class VerifyIntentBase(IVerifyIntent, ComponentBase):
    """Description of how a payload or artifact should be verified."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["VerifyIntentBase"] = "VerifyIntentBase"
    resource: Literal["VerifyIntent"] = ResourceTypes.VERIFY_INTENT.value
    format: Format
    mode: Mode
    options: Mapping[str, object] = Field(default_factory=dict)

    def __init__(self, *args, **data):
        bind_fields(IVerifyIntent, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "format": self.format,
            "mode": self.mode,
            "options": self.options,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IVerifyIntent, self
        ) == identity(IVerifyIntent, other)

    def __hash__(self):
        return hash(identity(IVerifyIntent, self))
