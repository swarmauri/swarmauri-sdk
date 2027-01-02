from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)


@ComponentBase.register_type(MeasurementBase, "OCRReadabilityMeasurement")
class OCRReadabilityMeasurement(ScalarMeasurementBase):
    """Score OCR transcription against the intended text by edit distance."""

    type: Literal["OCRReadabilityMeasurement"] = "OCRReadabilityMeasurement"
    unit: str = "fraction"

    def calculate(self, data: Any) -> float:
        """Supply (expected text, OCR output). The caller runs OCR. The
        score is case-sensitive and normalized by the longer
        length."""
        ref, text = data
        if not isinstance(ref, str) or not ref or not isinstance(text, str):
            raise ValueError("Expected nonempty reference and OCR string")
        prev = list(range(len(text) + 1))
        for i, a in enumerate(ref, 1):
            row = [i]
            for j, b in enumerate(text, 1):
                row.append(
                    min(prev[j] + 1, row[-1] + 1, prev[j - 1] + (a != b))
                )
            prev = row
        return 1 - prev[-1] / max(len(ref), len(text))
