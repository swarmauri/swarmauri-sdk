from pydantic import ConfigDict
from pydantic import BaseModel
from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    domain_fields,
)
from swarmauri_core.provenance.types import IVerificationPolicy


class VerificationPolicy(IVerificationPolicy, BaseModel):
    """Validated immutable VerificationPolicy value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    trusted_keys: tuple[bytes, ...] = ()
    candidate_keys: tuple[bytes, ...] = ()
    trust_anchors: str = ""

    def __init__(self, *args, **data):
        bind_fields(IVerificationPolicy, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(IVerificationPolicy)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IVerificationPolicy, self
        ) == identity(IVerificationPolicy, other)

    def __hash__(self):
        return hash(identity(IVerificationPolicy, self))
