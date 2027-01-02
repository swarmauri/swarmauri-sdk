from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np
from PIL import Image
from swarmauri_base.measurements.observations import rgb_pair


def tensor(image: Image.Image):
    import torch

    return (
        torch.from_numpy(np.array(image)).permute(2, 0, 1).float().unsqueeze(0)
        / 255
    )


@ComponentBase.register_type(MeasurementBase, "MSSSIMMeasurement")
class MSSSIMMeasurement(ScalarMeasurementBase):
    """Measure five-scale structural similarity with Gaussian windows."""

    type: Literal["MSSSIMMeasurement"] = "MSSSIMMeasurement"
    unit: str = "index"

    def calculate(self, data: Any) -> float:
        """Pass a pair of equally sized Pillow RGB images. Use at least
        161 pixels on each side. Install the model extra for
        PyTorch inference."""
        a, b = rgb_pair(data)
        from pytorch_msssim import ms_ssim

        if min(a.size) <= 160:
            raise ValueError("At least 161 pixels per dimension required")
        return ms_ssim(tensor(a), tensor(b), data_range=1.0).item()
