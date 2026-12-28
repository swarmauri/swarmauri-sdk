from pydantic import ConfigDict
from pydantic import BaseModel
from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    domain_fields,
)
from swarmauri_core.provenance.types import ISignedArtifact
from .Artifact import Artifact


from ._binary import ArtifactBytes


class SignedArtifact(ISignedArtifact, BaseModel):
    """Validated immutable SignedArtifact value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    artifact: Artifact
    evidence: ArtifactBytes | None = None

    def __init__(self, *args, **data):
        bind_fields(ISignedArtifact, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            key: getattr(self, key) for key in domain_fields(ISignedArtifact)
        }

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            ISignedArtifact, self
        ) == identity(ISignedArtifact, other)

    def __hash__(self):
        return hash(identity(ISignedArtifact, self))
