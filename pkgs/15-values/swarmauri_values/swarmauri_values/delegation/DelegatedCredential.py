"""DelegatedCredential validation and wire representation."""

from pydantic import BaseModel, ConfigDict, Field
from swarmauri_core.delegation.IDelegatedCredential import IDelegatedCredential

from swarmauri_values._record_fields import bind_fields, identity

from .Grant import Grant


class DelegatedCredential(IDelegatedCredential, BaseModel):
    """Return a credential alongside its server-side authority record."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    grant: Grant
    token: str = Field(repr=False)

    def __init__(self, *args, **data):
        """Accept the original positional field order and named fields."""
        bind_fields(IDelegatedCredential, args, data)
        super().__init__(**data)

    def public_payload(self) -> dict[str, object]:
        """Project the grant without forwarding the bearer token."""
        return {"grant": self.grant.to_payload()}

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
