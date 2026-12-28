from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.provenance.types import IVerificationResult
from .enums import Status


@ComponentBase.register_model()
class VerificationResultBase(IVerificationResult, ComponentBase):
    """Validated immutable VerificationResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["VerificationResultBase"] = "VerificationResultBase"
    resource: Literal["VerificationResult"] = (
        ResourceTypes.VERIFICATION_RESULT.value
    )
    status: Status
    findings: tuple[str, ...] = ()

    def __init__(self, *args, **data):
        bind_fields(IVerificationResult, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(IVerificationResult)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IVerificationResult, self
        ) == identity(IVerificationResult, other)

    def __hash__(self):
        return hash(identity(IVerificationResult, self))

    @property
    def trusted(self) -> bool:
        return self.status is Status.TRUSTED
