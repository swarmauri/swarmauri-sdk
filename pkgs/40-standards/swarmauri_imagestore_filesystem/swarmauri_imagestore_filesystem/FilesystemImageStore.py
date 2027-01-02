import asyncio
import json
from hashlib import sha256
from pathlib import Path
from typing import Any, Literal

from pydantic import Field, PrivateAttr, ValidationError
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.image_stores import ImageStoreBase
from swarmauri_base.image_stores import StoredImage
from swarmauri_storage_file import FileStorageAdapter


@ComponentBase.register_type(ImageStoreBase, "FilesystemImageStore")
class FilesystemImageStore(ImageStoreBase):
    """Persist each image as one atomically replaced filesystem object."""

    type: Literal["FilesystemImageStore"] = "FilesystemImageStore"
    root: Path = Field(frozen=True)
    _storage: FileStorageAdapter = PrivateAttr()

    def model_post_init(self, context: object) -> None:
        self._storage = FileStorageAdapter(self.root, prefix="images")

    @staticmethod
    def _key(image_id: str) -> str:
        if not image_id:
            raise ValueError("image id must not be empty")
        digest = sha256(image_id.encode()).hexdigest()
        return f"{digest[:2]}/{digest}.image"

    async def put(self, image: StoredImage) -> None:
        header = json.dumps(
            {
                "version": 1,
                "id": image.id,
                "media_type": image.media_type,
                "width": image.width,
                "height": image.height,
                "provenance": image.provenance,
                "sha256": image.sha256,
            }
        ).encode()
        payload = header + b"\n" + image.data
        await asyncio.to_thread(
            self._storage.put_blob, self._key(image.id), payload
        )

    @staticmethod
    def _parse_header(header: bytes) -> dict[str, Any]:
        """Validate the JSON header without including image bytes in errors."""
        try:
            metadata = json.loads(header)
        except (UnicodeDecodeError, json.JSONDecodeError) as exc:
            raise ValueError(
                "image object has an invalid JSON metadata header"
            ) from exc
        if not isinstance(metadata, dict):
            raise ValueError("image object has a non-object metadata header")
        required = ("version", "id", "media_type", "sha256")
        missing = [key for key in required if key not in metadata]
        if missing:
            fields = ", ".join(missing)
            raise ValueError(
                "image object metadata header is missing required fields: "
                f"{fields}"
            )
        if metadata.keys() - {*required, "width", "height", "provenance"}:
            raise ValueError("image object metadata has unexpected fields")
        version = metadata["version"]
        if type(version) is not int or version != 1:
            raise ValueError("image object has an unexpected version")
        if not all(
            isinstance(metadata[key], str)
            for key in ("id", "media_type", "sha256")
        ):
            raise ValueError(
                "image object metadata header has invalid field types"
            )
        for key in ("width", "height"):
            value = metadata.get(key)
            if value is not None and (type(value) is not int or value <= 0):
                raise ValueError(
                    "image object metadata has invalid dimensions"
                )
        provenance = metadata.get("provenance")
        if provenance is not None and not isinstance(provenance, str):
            raise ValueError("image object metadata has invalid provenance")
        return metadata

    async def get(self, image_id: str) -> StoredImage | None:
        """Return a stored image, or ``None`` when it does not exist.

        Args:
            image_id (str): Identifier of the image to load.

        Returns:
            StoredImage | None: The stored image, or None when missing.

        Raises:
            ValueError: If the stored header or checksum is invalid.
        """
        try:
            payload = await asyncio.to_thread(
                self._storage.get_blob, self._key(image_id)
            )
        except FileNotFoundError:
            return None
        header, separator, data = payload.partition(b"\n")
        if not separator:
            raise ValueError("image object is missing its metadata header")
        metadata = self._parse_header(header)
        if metadata["id"] != image_id:
            raise ValueError("image object has an unexpected id")
        expected_hash = metadata.pop("sha256")
        metadata.pop("version")
        try:
            image = StoredImage(data=data, **metadata)
        except ValidationError:
            # Model errors can include the raw image in their input context.
            raise ValueError(
                "image object contains invalid image data or metadata"
            ) from None
        if image.sha256 != expected_hash:
            raise ValueError("image object failed content verification")
        return image

    async def delete(self, image_id: str) -> None:
        await self._storage.remove_object(self._key(image_id))
