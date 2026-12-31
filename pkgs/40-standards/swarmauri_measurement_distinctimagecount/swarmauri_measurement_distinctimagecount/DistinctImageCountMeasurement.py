from typing import Literal, Any
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.ScalarMeasurementBase import (
    ScalarMeasurementBase,
)
import numpy as np


@ComponentBase.register_type(MeasurementBase, "DistinctImageCountMeasurement")
class DistinctImageCountMeasurement(ScalarMeasurementBase):
    """Count distinct canonical rendered pixel digests."""

    type: Literal["DistinctImageCountMeasurement"] = (
        "DistinctImageCountMeasurement"
    )
    unit: str = "count"

    def calculate(self, data: Any) -> float:
        """Supply an iterable of SHA-256 digest bytes on a common grid
        and mode. A packed block of 32-byte digests is also
        accepted."""
        if isinstance(data, bytes):
            if not data or len(data) % 32:
                raise ValueError("Invalid packed digest length")
            return len(np.unique(np.frombuffer(data, dtype="V32")))
        seen = set()
        for digest in data:
            if not isinstance(digest, bytes) or len(digest) != 32:
                raise ValueError("Expected SHA-256 digest bytes")
            seen.add(digest)
        if not seen:
            raise ValueError("No images")
        return len(seen)
