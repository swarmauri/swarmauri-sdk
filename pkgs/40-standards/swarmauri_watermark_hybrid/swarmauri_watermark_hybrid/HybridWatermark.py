"""Deterministic coefficient quantization with opt-in CRC-16 migration."""

from binascii import crc_hqx
from typing import Literal
import numpy as np
from pydantic import Field
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.watermarks import DwtDctWatermarkBase, WatermarkBase


@ComponentBase.register_type(WatermarkBase, "HybridWatermark")
class HybridWatermark(DwtDctWatermarkBase):
    """Blind adaptive Haar/DCT watermark with Reed-Solomon correction."""

    type: Literal["HybridWatermark"] = "HybridWatermark"
    legacy_crc16: bool = Field(default=False, strict=True, frozen=True)

    def _delta(self, phase, target):
        return (target * 0.5 - phase + 1) % 2 - 1

    def _votes(self, phase):
        return np.sin(np.pi * phase)

    def _legacy_payload(self, scores, index, shifted):
        # Only explicitly configured readers may accept the old weak check.
        if self.legacy_crc16 and self.payload_bytes == 6 and not shifted:
            if np.abs(scores[0]).sum() / index.size >= 0.65:
                frame = np.packbits(scores[0] > 0).tobytes()
                if crc_hqx(frame[:6], 0xFFFF) == int.from_bytes(
                    frame[6:], "big"
                ):
                    return frame[:6]
        return None
