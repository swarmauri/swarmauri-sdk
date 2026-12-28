from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

if TYPE_CHECKING:
    from pandas import Series
from swarmauri_core.measurements.types import Texts
from swarmauri_base.measurements.contracts import LengthMeasurementBase


@ComponentBase.register_type(MeasurementBase, "MinimumLengthMeasurement")
class MinimumLengthMeasurement(LengthMeasurementBase):
    """Find the length of the shortest string in a list or pandas Series."""

    type: Literal["MinimumLengthMeasurement"] = "MinimumLengthMeasurement"
    unit: str = "characters"

    def __call__(self, data: list[str] | Series) -> int | float:
        """Return the result and retain it as the latest measurement."""
        if isinstance(data, list):
            result = min(len(text) for text in data)
        else:
            # Let pandas apply its native missing-value rules.
            result = data.str.len().min()
            if hasattr(result, "item"):
                result = result.item()
        self.value = result
        return result

    def evaluate(self, value: Texts) -> int | float:
        return self(value)
