import re

from pydantic import BaseModel, ConfigDict
from swarmauri_core.credential_use import ICredentialRequest

from swarmauri_values._record_fields import (
    bind_fields,
    domain_fields,
    identity,
)

from .CredentialRef import CredentialRef
from .CredentialTarget import CredentialTarget


class CredentialRequest(ICredentialRequest, BaseModel):
    """Validated immutable CredentialRequest value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    caller: str
    target: CredentialTarget
    action: str
    correlation_id: str
    reference: CredentialRef | None = None
    scopes: tuple[str, ...] = ()

    def __init__(self, *args, **data):
        bind_fields(ICredentialRequest, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(ICredentialRequest)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICredentialRequest, self
        ) == identity(ICredentialRequest, other)

    def __hash__(self):
        return hash(identity(ICredentialRequest, self))

    def __post_init__(self):
        if (
            not isinstance(self.target, CredentialTarget)
            or not isinstance(self.scopes, tuple)
            or (
                self.reference is not None
                and (not isinstance(self.reference, CredentialRef))
            )
        ):
            raise ValueError("invalid request")
        for value in (
            self.caller,
            self.action,
            self.correlation_id,
            self.target.tenant,
            *self.scopes,
        ):
            if not re.fullmatch("[A-Za-z0-9_.:@-]{1,256}", value):
                raise ValueError("invalid field")
