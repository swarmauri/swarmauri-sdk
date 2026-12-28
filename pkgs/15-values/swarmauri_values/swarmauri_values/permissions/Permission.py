"""Permission validation and wire representation."""

from typing import Self

from pydantic import BaseModel, ConfigDict, StrictStr, model_validator
from swarmauri_core.permissions.IPermission import IPermission

from swarmauri_values._record_fields import bind_fields, identity


class Permission(IPermission, BaseModel):
    """Allow one exact action on one exact resource within a tenant."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    action: StrictStr
    target: StrictStr
    tenant: StrictStr

    def __init__(self, *args, **data):
        """Accept the original positional field order and named fields."""
        bind_fields(IPermission, args, data)
        if "resource" in data and "target" not in data:
            data["target"] = data.pop("resource")
        super().__init__(**data)

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not all(
            isinstance(value, str) and value
            for value in (self.action, self.target, self.tenant)
        ):
            raise ValueError("Permission fields must be non-empty")
        return self

    def to_payload(self) -> dict[str, object]:
        return {
            "action": self.action,
            "resource": self.target,
            "tenant": self.tenant,
        }

    def _identity(self):
        return identity(IPermission, self)

    def __eq__(self, other):
        return (
            type(self) is type(other) and self._identity() == other._identity()
        )

    def __hash__(self):
        return hash(self._identity())
