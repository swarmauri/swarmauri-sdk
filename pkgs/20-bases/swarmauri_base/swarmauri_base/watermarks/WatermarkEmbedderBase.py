from typing import Generic, Literal, TypeVar

from pydantic import Field
from swarmauri_core.watermarks import IWatermarkEmbedder
from swarmauri_base.ComponentBase import ComponentBase, ResourceTypes

ImageT = TypeVar("ImageT")


class _WatermarkComponent(ComponentBase, Generic[ImageT]):
    """Keep Pydantic before Generic in the method resolution order."""


@ComponentBase.register_model()
class WatermarkEmbedderBase(
    IWatermarkEmbedder[ImageT], _WatermarkComponent[ImageT]
):
    """Common resource for visible renderers and blind codecs."""

    resource: str = Field(default=ResourceTypes.WATERMARK.value, frozen=True)
    type: Literal["WatermarkEmbedderBase"] = "WatermarkEmbedderBase"
