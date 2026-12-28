"""Fraction of events in a nonempty population of typed observations."""

from swarmauri_base.ComponentBase import ComponentBase
from abc import abstractmethod
from typing import ClassVar
from .MeasurementBase import MeasurementBase
from .MeasurementCalculateMixin import MeasurementCalculateMixin


_UNSET = object()


@ComponentBase.register_model()
class FractionMeasurementBase(MeasurementCalculateMixin, MeasurementBase):
    """One tuple per observation. Declare whether events are defects."""

    unit: str = "fraction"
    adverse: ClassVar[bool] = False

    @staticmethod
    @abstractmethod
    def event(*values) -> bool:
        """Classify one observation."""

    @staticmethod
    def flag(value: bool) -> bool:
        if type(value) is not bool:
            raise ValueError("Expected explicit boolean evidence")
        return value

    def classify(self, data):
        events = []
        for row in data:
            if not isinstance(row, tuple):
                raise TypeError("Each observation must be a tuple")
            events.append(self.flag(self.event(*row)))
        if not events:
            raise ValueError("No observations")
        self.update(sum(events) / len(events))
        return events

    def calculate(self, data=_UNSET) -> float:
        """Use supplied observations or read the last calculated fraction."""
        if data is _UNSET:
            if self.value is None:
                raise ValueError("No observations")
            return self.value
        self.classify(data)
        return self.value

    def evaluate(self, data) -> float:
        return self.calculate(data)
