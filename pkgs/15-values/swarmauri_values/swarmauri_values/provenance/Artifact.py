from pydantic import ConfigDict, Field
from pydantic import BaseModel
from swarmauri_values._record_fields import (
    bind_fields,
    identity,
    domain_fields,
)
from swarmauri_core.provenance.types import IArtifact


from ._binary import ArtifactBytes


class Artifact(IArtifact, BaseModel):
    """Validated immutable Artifact value."""

    model_config = ConfigDict(
        frozen=True, strict=True, extra="forbid", arbitrary_types_allowed=True
    )
    content: ArtifactBytes = Field(repr=False)
    media_type: str
    name: str
    provider: str | None = None
    model: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IArtifact, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {key: getattr(self, key) for key in domain_fields(IArtifact)}

    def revised(self, **changes):
        return type(self)(**(self.to_payload() | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IArtifact, self
        ) == identity(IArtifact, other)

    def __hash__(self):
        return hash(identity(IArtifact, self))
