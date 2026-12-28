from typing import Literal

from pydantic import PrivateAttr
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.image_stores import ImageStoreBase
from swarmauri_core.image_stores import IStoredImage


@ComponentBase.register_type(ImageStoreBase, "MemoryImageStore")
class MemoryImageStore(ImageStoreBase):
    """Keep complete image records in RAM for the lifetime of this store."""

    type: Literal["MemoryImageStore"] = "MemoryImageStore"
    _images: dict[str, IStoredImage] = PrivateAttr(default_factory=dict)

    async def put(self, image: IStoredImage) -> None:
        self._images[image.id] = image

    async def get(self, image_id: str) -> IStoredImage | None:
        return self._images.get(image_id)

    async def delete(self, image_id: str) -> None:
        self._images.pop(image_id, None)
