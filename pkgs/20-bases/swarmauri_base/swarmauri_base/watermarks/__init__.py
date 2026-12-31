"""The transform codec is loaded only when the watermark extra is used."""

from typing import TYPE_CHECKING
from .WatermarkEmbedderBase import WatermarkEmbedderBase
from .WatermarkBase import WatermarkBase

__all__ = ["WatermarkBase", "WatermarkEmbedderBase", "DwtDctWatermarkBase"]

if TYPE_CHECKING:
    from ._dwt_dct import DwtDctWatermarkBase


def __getattr__(name):
    if name == "DwtDctWatermarkBase":
        from ._dwt_dct import DwtDctWatermarkBase

        globals()[name] = DwtDctWatermarkBase
        return DwtDctWatermarkBase
    raise AttributeError(name)
