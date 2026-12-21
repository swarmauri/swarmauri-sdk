from __future__ import annotations

from typing import TYPE_CHECKING, Literal

from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase

if TYPE_CHECKING:
    from pandas import Series
from swarmauri_core.measurements.types import Numbers
from swarmauri_base.measurements.contracts import NumericMeasurementBase


@ComponentBase.register_type(MeasurementBase, "MinimumMeasurement")
class MinimumMeasurement(NumericMeasurementBase):
    """Find the smallest number in a list or pandas Series."""

    type: Literal["MinimumMeasurement"] = "MinimumMeasurement"
    unit: str = ""

    def __call__(self, data: list[int | float] | Series) -> int | float:
        """Return the result and retain it as the latest measurement."""
        if isinstance(data, list):
            result = min(data)
        else:
            # Let pandas apply its native missing-value rules.
            result = data.min()
            if hasattr(result, "item"):
                result = result.item()
        self.value = result
        return result

    def evaluate(self, value: Numbers) -> int | float:
        return self(value)
