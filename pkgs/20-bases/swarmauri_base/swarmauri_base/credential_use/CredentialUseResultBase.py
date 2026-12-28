from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.credential_use import ICredentialUseResult
from .enums import Outcome


@ComponentBase.register_model()
class CredentialUseResultBase(ICredentialUseResult, ComponentBase):
    """Validated immutable CredentialUseResult value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["CredentialUseResultBase"] = "CredentialUseResultBase"
    resource: Literal["CredentialUseResult"] = (
        ResourceTypes.CREDENTIAL_USE_RESULT.value
    )
    outcome: Outcome

    def __init__(self, *args, **data):
        bind_fields(ICredentialUseResult, args, data)
        super().__init__(**data)
        self.__post_init__()

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(ICredentialUseResult)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ICredentialUseResult, self
        ) == identity(ICredentialUseResult, other)

    def __hash__(self):
        return hash(identity(ICredentialUseResult, self))

    def __post_init__(self):
        if not isinstance(self.outcome, Outcome):
            raise TypeError("invalid outcome")
