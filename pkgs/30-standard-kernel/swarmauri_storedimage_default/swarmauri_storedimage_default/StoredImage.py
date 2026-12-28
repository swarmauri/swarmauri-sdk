"""Image bytes with caller-supplied metadata."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.image_stores import StoredImageBase


@ComponentBase.register_type(StoredImageBase, "StoredImage")
class StoredImage(StoredImageBase):
    """Image bytes with caller-supplied metadata."""

    type: Literal["StoredImage"] = "StoredImage"
