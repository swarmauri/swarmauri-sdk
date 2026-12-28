"""Stateless computation with the standard last-value interface."""

from swarmauri_base.ComponentBase import ComponentBase
from abc import abstractmethod
from typing import Any
from swarmauri_base.measurements.MeasurementBase import MeasurementBase


_UNSET = object()


@ComponentBase.register_model()
class ScalarMeasurementBase(MeasurementBase):
    unit: str = "fraction"

    @abstractmethod
    def calculate(self, data: Any) -> float:
        """Return a scalar for a complete observation or batch."""

    def evaluate(self, data: Any) -> float:
        self.value = float(self.calculate(data))
        return self.value

    def __call__(self, data: Any = _UNSET, **kwargs: Any) -> float | None:
        if data is _UNSET:
            return super().__call__(**kwargs)
        if kwargs:
            raise TypeError("Unexpected arguments for a scalar measurement")
        return self.evaluate(data)
