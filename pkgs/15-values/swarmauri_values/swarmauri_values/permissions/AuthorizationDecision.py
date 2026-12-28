"""AuthorizationDecision validation and wire representation."""

from pydantic import BaseModel, ConfigDict
from swarmauri_core.permissions.IAuthorizationDecision import (
    IAuthorizationDecision,
)

from swarmauri_values._record_fields import bind_fields, identity


class AuthorizationDecision(IAuthorizationDecision, BaseModel):
    """Return a decision without silently granting missing permissions."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    allowed: bool
    reason: str = ""

    def __init__(self, *args, **data):
        """Accept the original positional field order and named fields."""
        bind_fields(IAuthorizationDecision, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "allowed": self.allowed,
            "reason": self.reason,
        }

    def _identity(self):
        return identity(IAuthorizationDecision, self)

    def __eq__(self, other):
        return (
            type(self) is type(other) and self._identity() == other._identity()
        )

    def __hash__(self):
        return hash(self._identity())
