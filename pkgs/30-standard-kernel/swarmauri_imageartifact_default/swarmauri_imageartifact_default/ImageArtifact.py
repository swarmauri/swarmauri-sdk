"""Describe a stored image and its generation details."""

from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.image_gens import ImageArtifactBase


@ComponentBase.register_type(ImageArtifactBase, "ImageArtifact")
class ImageArtifact(ImageArtifactBase):
    """Describe a stored image and its generation details."""

    type: Literal["ImageArtifact"] = "ImageArtifact"
