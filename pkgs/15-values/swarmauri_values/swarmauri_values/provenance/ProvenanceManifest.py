from typing import Any
from pydantic import ConfigDict
from pydantic import BaseModel
from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    domain_fields,
)
from swarmauri_core.provenance.types import IProvenanceManifest


class ProvenanceManifest(IProvenanceManifest, BaseModel):
    """Validated immutable ProvenanceManifest value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    format: str
    data: dict[str, Any]

    def __init__(self, *args, **data):
        bind_fields(IProvenanceManifest, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key)
            for key in domain_fields(IProvenanceManifest)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IProvenanceManifest, self
        ) == identity(IProvenanceManifest, other)

    def __hash__(self):
        return hash(identity(IProvenanceManifest, self))
