"""Learned coefficient coding with CPU-only NumPy inference."""

from typing import Literal
import numpy as np
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.watermarks import WatermarkBase, DwtDctWatermarkBase
from ._weights import ENCODER, DECODER


def _infer(weights, features):
    for i in (0, 2, 4):
        features = features @ np.asarray(weights[i]).T + weights[i + 1]
        if i != 4:
            features = np.tanh(features)
    return features[..., 0]


@ComponentBase.register_type(WatermarkBase, "NeuralWatermark")
class NeuralWatermark(DwtDctWatermarkBase):
    """Use paired neural networks trained on synthetic DCT channels."""

    type: Literal["NeuralWatermark"] = "NeuralWatermark"
    legacy_crc16: Literal[False] = False

    def _delta(self, phase, target):
        features = np.stack(((phase + 1) % 2 - 1, target), axis=-1)
        return np.tanh(_infer(ENCODER, features))

    def _votes(self, phase):
        features = ((phase + 1) % 2 - 1)[..., None]
        return np.tanh(_infer(DECODER, features) / 2)
