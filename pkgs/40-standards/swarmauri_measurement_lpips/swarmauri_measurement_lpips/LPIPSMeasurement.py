from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from PIL import Image
from swarmauri_base.measurements.observations import rgb_pair
from functools import lru_cache


def tensor(image: Image.Image):
    import torch

    return (
        torch.from_numpy(np.array(image)).permute(2, 0, 1).float().unsqueeze(0)
        / 255
    )


@lru_cache(maxsize=1)
def model():
    from lpips import LPIPS

    return LPIPS(net="squeeze", verbose=False).eval()


@ComponentBase.register_type(MeasurementBase, "LPIPSMeasurement")
class LPIPSMeasurement(ScalarMeasurementBase):
    """Measure learned perceptual distance with SqueezeNet LPIPS v0.1."""

    type: Literal["LPIPSMeasurement"] = "LPIPSMeasurement"
    unit: str = "index"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Install the
        model extra on Python 3.12. Initial use downloads
        SqueezeNet weights through torchvision. Use at least
        64 pixels per side."""
        a, b = rgb_pair(data)
        import torch

        if min(a.size) < 64:
            raise ValueError("Use images at least 64 pixels per side")
        with torch.inference_mode():
            return model()(tensor(a), tensor(b), normalize=True).item()
