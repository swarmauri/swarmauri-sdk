from typing import Literal

from pydantic import PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.image_stores import ImageStoreBase
from swarmauri_core.image_stores import StoredImage


@ComponentBase.register_type(ImageStoreBase, "MemoryImageStore")
class MemoryImageStore(ImageStoreBase):
    """Keep complete image records in RAM for the lifetime of this store."""

    type: Literal["MemoryImageStore"] = "MemoryImageStore"
    _images: dict[str, StoredImage] = PrivateAttr(default_factory=dict)

    async def put(self, image: StoredImage) -> None:
        self._images[image.id] = image

    async def get(self, image_id: str) -> StoredImage | None:
        return self._images.get(image_id)

    async def delete(self, image_id: str) -> None:
        self._images.pop(image_id, None)
