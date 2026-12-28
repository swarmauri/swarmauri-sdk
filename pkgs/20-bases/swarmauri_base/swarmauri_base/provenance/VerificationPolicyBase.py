from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.provenance.types import IVerificationPolicy


@ComponentBase.register_model()
class VerificationPolicyBase(IVerificationPolicy, ComponentBase):
    """Validated immutable VerificationPolicy value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["VerificationPolicyBase"] = "VerificationPolicyBase"
    resource: Literal["VerificationPolicy"] = (
        ResourceTypes.VERIFICATION_POLICY.value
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
