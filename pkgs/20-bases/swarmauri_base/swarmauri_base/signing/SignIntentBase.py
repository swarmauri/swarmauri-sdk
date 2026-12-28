"""Description of how a payload should be signed."""

from typing import Literal, Self
from typing import Mapping
from swarmauri_core.signing.intent import Mode, Format
from pydantic import ConfigDict, Field
from swarmauri_core.signing import ISignIntent
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class SignIntentBase(ISignIntent, ComponentBase):
    """Description of how a payload should be signed."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["SignIntentBase"] = "SignIntentBase"
    resource: Literal["SignIntent"] = ResourceTypes.SIGN_INTENT.value
    format: Format
    mode: Mode
    alg: str
    key_ref: str | None = None
    key_id: str | None = None
    hash_alg: str = "sha256"
    options: Mapping[str, object] = Field(default_factory=dict)

    def __init__(self, *args, **data):
        bind_fields(ISignIntent, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "format": self.format,
            "mode": self.mode,
            "alg": self.alg,
            "key_ref": self.key_ref,
            "key_id": self.key_id,
            "hash_alg": self.hash_alg,
            "options": self.options,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ISignIntent, self
        ) == identity(ISignIntent, other)

    def __hash__(self):
        return hash(identity(ISignIntent, self))
