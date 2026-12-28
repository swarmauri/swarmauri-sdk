import asyncio
import json
from hashlib import sha256
from pathlib import Path
from typing import Literal

from pydantic import Field, PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.image_stores import ImageStoreBase
from swarmauri_storedimage_default import StoredImage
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

    async def get(self, image_id: str) -> StoredImage | None:
        try:
            payload = await asyncio.to_thread(
                self._storage.get_blob, self._key(image_id)
            )
        except FileNotFoundError:
            return None
        header, separator, data = payload.partition(b"\n")
        if not separator:
            raise ValueError("image object is missing its metadata header")
        metadata = json.loads(header)
        if metadata.pop("version") != 1 or metadata["id"] != image_id:
            raise ValueError("image object has an unexpected version or id")
        expected_hash = metadata.pop("sha256")
        image = StoredImage(data=data, **metadata)
        if image.sha256 != expected_hash:
            raise ValueError("image object failed content verification")
        return image

    async def delete(self, image_id: str) -> None:
        await self._storage.remove_object(self._key(image_id))
