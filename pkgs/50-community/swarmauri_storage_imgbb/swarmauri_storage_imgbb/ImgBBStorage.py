from base64 import b64encode
from io import BytesIO
from typing import Literal, NamedTuple

import httpx
from PIL import Image
from pydantic import Field, SecretStr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.storage import ImageStorageBase


class ImageUpload(NamedTuple):
    """Public ImgBB receipt with the requested lifetime in seconds."""

    url: str
    provider_id: str
    expiration_seconds: int | None = None


@ComponentBase.register_type(ImageStorageBase, "ImgBBStorage")
class ImgBBStorage(ImageStorageBase):
    """Host images on ImgBB. An injected HTTP client remains caller-owned."""

    type: Literal["ImgBBStorage"] = "ImgBBStorage"
    api_key: SecretStr = Field(exclude=True, repr=False, min_length=1)
    client: httpx.Client | None = Field(default=None, exclude=True, repr=False)

    def upload(
        self,
        image: bytes,
        *,
        name: str | None = None,
        expiration: int | None = None,
    ) -> ImageUpload:
        """Submit encoded bytes and return only public receipt fields."""
        if not image or len(image) > 32 * 1024 * 1024:
            raise ValueError("Expected a nonempty image up to 32 MB")
        if expiration is not None and (
            type(expiration) is not int or not 60 <= expiration <= 15_552_000
        ):
            raise ValueError("ImgBB expiration must be 60 to 15552000 seconds")
        form = {
            "key": self.api_key.get_secret_value(),
            "image": b64encode(image).decode("ascii"),
        }
        if name is not None:
            form["name"] = name
        if expiration is not None:
            form["expiration"] = str(expiration)
        transport = self.client if self.client is not None else httpx
        response = transport.post(
            "https://api.imgbb.com/1/upload",
            data=form,
            timeout=30,
            follow_redirects=False,
        )
        response.raise_for_status()
        result = response.json()
        if not isinstance(result, dict) or result.get("success") is not True:
            raise ValueError("ImgBB rejected the upload")
        data = result.get("data")
        if not isinstance(data, dict) or not all(
            isinstance(data.get(k), str) and data[k].strip()
            for k in ("id", "url")
        ):
            raise ValueError("Invalid ImgBB upload receipt")
        return ImageUpload(data["url"], data["id"], expiration)

    def upload_image(
        self,
        image: Image.Image,
        *,
        name: str | None = None,
        expiration: int | None = None,
    ) -> ImageUpload:
        """Encode a Pillow image as PNG."""
        buffer = BytesIO()
        image.save(buffer, format="PNG")
        return self.upload(buffer.getvalue(), name=name, expiration=expiration)
