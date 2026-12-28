from typing import Literal
from pydantic import ConfigDict
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity, domain_fields
from swarmauri_core.provenance.types import ISignedArtifact
from .ArtifactBase import ArtifactBase


@ComponentBase.register_model()
class SignedArtifactBase(ISignedArtifact, ComponentBase):
    """Validated immutable SignedArtifact value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["SignedArtifactBase"] = "SignedArtifactBase"
    resource: Literal["SignedArtifact"] = ResourceTypes.SIGNED_ARTIFACT.value
    artifact: ArtifactBase
    evidence: bytes | None = None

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
