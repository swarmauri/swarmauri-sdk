from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.credential_use import ICredentialRequest
import re
from .CredentialRefBase import CredentialRefBase
from .CredentialTargetBase import CredentialTargetBase


@ComponentBase.register_model()
class CredentialRequestBase(ICredentialRequest, ComponentBase):
    """Validated immutable CredentialRequest value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CredentialRequestBase"] = "CredentialRequestBase"
    resource: Literal["CredentialRequest"] = (
        ResourceTypes.CREDENTIAL_REQUEST.value
    )
    caller: str
    target: CredentialTargetBase
    action: str
    correlation_id: str
    reference: CredentialRefBase | None = None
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
            not isinstance(self.target, CredentialTargetBase)
            or not isinstance(self.scopes, tuple)
            or (
                self.reference is not None
                and (not isinstance(self.reference, CredentialRefBase))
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
