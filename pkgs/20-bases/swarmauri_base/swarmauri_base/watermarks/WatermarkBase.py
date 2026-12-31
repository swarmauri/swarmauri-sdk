from typing import Literal, TypeVar, Generic
from .WatermarkEmbedderBase import WatermarkEmbedderBase
from swarmauri_core.watermarks import (
    IWatermarkExtractor,
    IWatermarkDetector,
)
from swarmauri_base.ComponentBase import ComponentBase

ImageT = TypeVar("ImageT")


@ComponentBase.register_model()
class WatermarkBase(
    WatermarkEmbedderBase[ImageT],
    IWatermarkExtractor[ImageT],
    IWatermarkDetector[ImageT],
    Generic[ImageT],
):
    """Blind watermark codec. A detection does not establish authorship."""

    type: Literal["WatermarkBase"] = "WatermarkBase"

    def detect(self, image: ImageT) -> bool:
        return self.extract(image) is not None

    @staticmethod
    def validate_payload(payload: bytes, size: int) -> None:
        if not isinstance(payload, bytes) or len(payload) != size:
            raise ValueError(f"Expected exactly {size} payload bytes")
