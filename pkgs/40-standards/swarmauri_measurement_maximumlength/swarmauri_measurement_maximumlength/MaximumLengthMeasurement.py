from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

if TYPE_CHECKING:
    from pandas import Series


@ComponentBase.register_type(MeasurementBase, "MaximumLengthMeasurement")
class MaximumLengthMeasurement(MeasurementBase):
    """Find the length of the longest string in a list or pandas Series."""

    type: Literal["MaximumLengthMeasurement"] = "MaximumLengthMeasurement"
    unit: str = "characters"

    def __call__(self, data: list[str] | Series) -> int | float:
        """Return the result and retain it as the latest measurement."""
        if isinstance(data, list):
            result = max(len(text) for text in data)
        else:
            # Let pandas apply its native missing-value rules.
            result = data.str.len().max()
            if hasattr(result, "item"):
                result = result.item()
        self.value = result
        return result

    def evaluate(self, value):
        return self(value)
