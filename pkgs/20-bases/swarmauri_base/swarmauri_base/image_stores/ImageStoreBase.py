from typing import Literal

from swarmauri_core.image_stores import IImageStore

from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes


@ComponentBase.register_model()
class ImageStoreBase(IImageStore, ComponentBase):
    """Base component for image stores."""

    resource: Literal["ImageStore"] = ResourceTypes.IMAGE_STORE.value
    type: Literal["ImageStoreBase"] = "ImageStoreBase"
