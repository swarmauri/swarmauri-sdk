"""Image bytes with caller-supplied metadata."""

from hashlib import sha256
from typing import Literal, Self
from pydantic import ConfigDict, Field, model_validator, field_validator
from swarmauri_core.image_stores import IStoredImage
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes
from swarmauri_base._record_fields import bind_fields, identity


@ComponentBase.register_model()
class StoredImageBase(IStoredImage, ComponentBase):
    """Image bytes with caller-supplied metadata."""

    model_config = ConfigDict(
        frozen=True, extra="forbid", arbitrary_types_allowed=True
    )
    type: Literal["StoredImageBase"] = "StoredImageBase"
    resource: Literal["StoredImage"] = ResourceTypes.STORED_IMAGE.value
    id: str = Field(...)
    data: bytes
    media_type: str
    width: int | None = None
    height: int | None = None
    provenance: str | None = None

    def __init__(self, *args, **data):
        bind_fields(IStoredImage, args, data)
        super().__init__(**data)

    def to_payload(self) -> dict[str, object]:
        return {
            "id": self.id,
            "data": self.data,
            "media_type": self.media_type,
            "width": self.width,
            "height": self.height,
            "provenance": self.provenance,
        }

    def revised(self, **changes: object) -> Self:
        fields = {key: getattr(self, key) for key in type(self).model_fields}
        return type(self)(**(fields | changes))

    def __eq__(self, other):
        return type(self) is type(other) and identity(
            IStoredImage, self
        ) == identity(IStoredImage, other)

    def __hash__(self):
        return hash(identity(IStoredImage, self))

    @field_validator("data", mode="before")
    @classmethod
    def _immutable_bytes(cls, data):
        if not isinstance(data, bytes):
            raise TypeError("image data must be immutable bytes")
        return data

    @model_validator(mode="after")
    def _validate_record(self) -> Self:
        if not self.id or not self.data:
            raise ValueError("image id and data must not be empty")
        if not isinstance(self.data, bytes):
            raise TypeError("image data must be immutable bytes")
        if (
            not self.media_type.startswith("image/")
            or len(self.media_type) == 6
        ):
            raise ValueError("media_type must identify an image")
        if any(
            (
                value is not None and value <= 0
                for value in (self.width, self.height)
            )
        ):
            raise ValueError("image dimensions must be positive")
        return self

    @property
    def sha256(self) -> str:
        return sha256(self.data).hexdigest()
