"""Population rates and full-reference quality metrics for watermark trials."""

from collections.abc import Iterable
from typing import Literal
from PIL import Image
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase


from swarmauri_measurement_payloadrecovery import PayloadRecoveryMeasurement
from swarmauri_measurement_falsepositiverate import (
    FalsePositiveRateMeasurement,
)
from swarmauri_measurement_psnr import PSNRMeasurement
from swarmauri_measurement_ssim import SSIMMeasurement
from swarmauri_measurement_watermarkcoverage import (
    WatermarkCoverageMeasurement,
)
from swarmauri_measurement_strongcoverage import StrongCoverageMeasurement
from swarmauri_measurement_meandelta import MeanDeltaMeasurement

_PROVIDERS = {
    "recovery": PayloadRecoveryMeasurement,
    "false_positive": FalsePositiveRateMeasurement,
    "psnr": PSNRMeasurement,
    "ssim": SSIMMeasurement,
    "coverage": WatermarkCoverageMeasurement,
    "strong_coverage": StrongCoverageMeasurement,
    "mean_delta": MeanDeltaMeasurement,
}


@ComponentBase.register_type(MeasurementBase, "WatermarkMeasurement")
class WatermarkMeasurement(MeasurementBase):
    """Compute blind extraction rates and full-reference fidelity."""

    type: Literal["WatermarkMeasurement"] = "WatermarkMeasurement"
    unit: str = "fraction"

    def recovery(self, trials: Iterable[tuple[bytes, bytes | None]]) -> float:
        return self(metric="recovery", data=trials)

    def false_positive(self, controls: Iterable[bytes | None]) -> float:
        return self(metric="false_positive", data=controls)

    def quality(
        self,
        original: Image.Image,
        marked: Image.Image,
        metric: Literal["psnr", "ssim"],
    ) -> float:
        if metric not in ("psnr", "ssim"):
            raise ValueError("Unknown quality metric")
        return self(metric=metric, data=(original, marked))

    @staticmethod
    def visible_scores(
        original: Image.Image, marked: Image.Image
    ) -> dict[str, float]:
        return {
            key: _PROVIDERS[key]().evaluate((original, marked))
            for key in ("coverage", "strong_coverage", "mean_delta")
        }

    def __call__(self, *, metric: str, data) -> float:
        if metric not in _PROVIDERS:
            raise ValueError("Unknown watermark metric")
        provider = _PROVIDERS[metric]()
        self.value = provider.evaluate(data)
        self.unit = provider.unit
        return self.value
