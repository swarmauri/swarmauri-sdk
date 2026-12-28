from base64 import b64decode
from pathlib import Path
from typing import Literal

from pydantic import Field
from swarmauri_core.storage import IImageStorage, IImageUpload
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ImageStorageBase(IImageStorage, ComponentBase):
    """Adapt common image sources to the provider's binary upload."""

    resource: str = Field(
        default=ResourceTypes.IMAGE_STORAGE.value, frozen=True
    )
    type: Literal["ImageStorageBase"] = "ImageStorageBase"

    def upload_file(
        self,
        path: str | Path,
        *,
        name: str | None = None,
        expiration: int | None = None,
    ) -> IImageUpload:
        """Upload a local file without disclosing the path to the provider."""
        return self.upload(
            Path(path).read_bytes(), name=name, expiration=expiration
        )

    def upload_base64(
        self,
        data: str,
        *,
        name: str | None = None,
        expiration: int | None = None,
    ) -> IImageUpload:
        """Decode raw base64 locally before calling the provider."""
        return self.upload(
            b64decode(data, validate=True), name=name, expiration=expiration
        )
