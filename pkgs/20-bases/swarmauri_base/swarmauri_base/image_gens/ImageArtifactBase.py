"""Describe a stored image and its generation details."""

from typing import Literal, Self
from pydantic import ConfigDict
from swarmauri_core.image_gens import IImageArtifact
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class ImageArtifactBase(IImageArtifact, ComponentBase):
    """Describe a stored image and its generation details."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["ImageArtifactBase"] = "ImageArtifactBase"
    resource: Literal["ImageArtifact"] = ResourceTypes.IMAGE_ARTIFACT.value
    artifact_id: str
    media_type: str
    byte_count: int
    provider: str | None = None
    model: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IImageArtifact, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "artifact_id": self.artifact_id,
            "media_type": self.media_type,
            "byte_count": self.byte_count,
            "provider": self.provider,
            "model": self.model,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IImageArtifact, self
        ) == identity(IImageArtifact, other)

    def __hash__(self):
        return hash(identity(IImageArtifact, self))
