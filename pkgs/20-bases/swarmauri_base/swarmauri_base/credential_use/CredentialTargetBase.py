from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.credential_use import ICredentialTarget
import re
from urllib.parse import urlsplit


@ComponentBase.register_model()
class CredentialTargetBase(ICredentialTarget, ComponentBase):
    """Validated immutable CredentialTarget value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CredentialTargetBase"] = "CredentialTargetBase"
    resource: Literal["CredentialTarget"] = (
        ResourceTypes.CREDENTIAL_TARGET.value
    )
    tenant: str
    origin: str

    def __init__(self, *args, **data):
        bind_fields(ICredentialTarget, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(ICredentialTarget)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICredentialTarget, self
        ) == identity(ICredentialTarget, other)

    def __hash__(self):
        return hash(identity(ICredentialTarget, self))

    def __post_init__(self):
        u = urlsplit(self.origin)
        if (
            not self.tenant
            or u.scheme not in {"https", "ssh", "db"}
            or (not u.hostname)
            or (not re.fullmatch("[a-z0-9.-]+", u.hostname))
            or (
                self.origin
                != f"{u.scheme}://{u.hostname}"
                + (f":{u.port}" if u.port else "")
            )
        ):
            raise ValueError("exact origin required")
