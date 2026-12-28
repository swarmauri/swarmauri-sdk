from pydantic import BaseModel, ConfigDict
from swarmauri_core.credential_use import IVaultStatus

from swarmauri_values._record_fields import (
    bind_fields,
    domain_fields,
    identity,
)


class VaultStatus(IVaultStatus, BaseModel):
    """Validated immutable VaultStatus value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    locked: bool
    actions: tuple[str, ...] = ()

    def __init__(self, *args, **data):
        bind_fields(IVaultStatus, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {key: getattr(self, key) for key in domain_fields(IVaultStatus)}

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IVaultStatus, self
        ) == identity(IVaultStatus, other)

    def __hash__(self):
        return hash(identity(IVaultStatus, self))
