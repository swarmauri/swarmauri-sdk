"""Grant validation and wire representation."""

from typing import Literal, Self
from pydantic import ConfigDict, model_validator
from swarmauri_base._record_fields import bind_fields, identity
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_core.delegation.IGrant import IGrant
from swarmauri_core.permissions import IPermission


@ComponentBase.register_model()
class GrantBase(IGrant, ComponentBase):
    """Authorize a holder within a task and optional parent grant."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["GrantBase"] = "GrantBase"
    resource: Literal["Grant"] = ResourceTypes.GRANT.value
    grant_id: str
    task_id: str
    subject: str
    holder: str
    tenant: str
    permissions: tuple[IPermission, ...]
    expires_at: int
    remaining_depth: int
    parent_id: str | None = None
    revoked: bool = False
    revision: int = 0

    def __init__(self, *args, **data):
        """Accept the original positional field order and named fields."""
        bind_fields(IGrant, args, data)
        super().__init__(**data)

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if self.remaining_depth < 0:
            raise ValueError("Delegation depth must be non-negative")
        if not all((self.grant_id, self.task_id, self.subject, self.holder)):
            raise ValueError("Grant identity fields must be non-empty")
        if any(p.tenant != self.tenant for p in self.permissions):
            raise ValueError("Grant permissions must belong to its tenant")
        return self

    def to_payload(self) -> dict[str, object]:
        return {
            "grant_id": self.grant_id,
            "task_id": self.task_id,
            "subject": self.subject,
            "holder": self.holder,
            "tenant": self.tenant,
            "permissions": tuple(p.to_payload() for p in self.permissions),
            "expires_at": self.expires_at,
            "remaining_depth": self.remaining_depth,
            "parent_id": self.parent_id,
            "revoked": self.revoked,
            "revision": self.revision,
        }

    def revised(self, **changes: object) -> Self:
        fields = {k: getattr(self, k) for k in type(self).model_fields}
        return type(self)(**(fields | changes))

    def _identity(self):
        return identity(IGrant, self)

    def __eq__(self, other):
        return (
            type(self) is type(other) and self._identity() == other._identity()
        )

    def __hash__(self):
        return hash(self._identity())
