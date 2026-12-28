from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.credential_use import ICredentialRef
import re


@ComponentBase.register_model()
class CredentialRefBase(ICredentialRef, ComponentBase):
    """Validated immutable CredentialRef value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CredentialRefBase"] = "CredentialRefBase"
    resource: Literal["CredentialRef"] = ResourceTypes.CREDENTIAL_REF.value
    id: str
    revision: int

    def __init__(self, *args, **data):
        bind_fields(ICredentialRef, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(ICredentialRef)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICredentialRef, self
        ) == identity(ICredentialRef, other)

    def __hash__(self):
        return hash(identity(ICredentialRef, self))

    def __post_init__(self):
        if (
            type(self.revision) is not int
            or self.revision < 1
            or (not re.fullmatch("[A-Za-z0-9_.:-]{1,256}", self.id))
        ):
            raise ValueError("invalid reference")
