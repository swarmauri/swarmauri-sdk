"""DelegatedCredential validation and wire representation."""

from typing import Literal
from pydantic import ConfigDict, Field
from swarmauri_base._record_fields import bind_fields, identity
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_core.delegation.IDelegatedCredential import IDelegatedCredential
from swarmauri_core.delegation.IGrant import IGrant


@ComponentBase.register_model()
class DelegatedCredentialBase(IDelegatedCredential, ComponentBase):
    """Return a credential alongside its server-side authority record."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["DelegatedCredentialBase"] = "DelegatedCredentialBase"
    resource: Literal["DelegatedCredential"] = (
        ResourceTypes.DELEGATED_CREDENTIAL.value
    )
    grant: IGrant
    token: str = Field(repr=False)

    def __init__(self, *args, **data):
        """Accept the original positional field order and named fields."""
        bind_fields(IDelegatedCredential, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "grant": self.grant.to_payload(),
            "token": self.token,
        }

    def _identity(self):
        return identity(IDelegatedCredential, self)

    def __eq__(self, other):
        return (
            type(self) is type(other) and self._identity() == other._identity()
        )

    def __hash__(self):
        return hash(self._identity())
