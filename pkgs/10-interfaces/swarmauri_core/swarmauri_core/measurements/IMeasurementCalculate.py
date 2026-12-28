from abc import ABCMeta, abstractmethod
from typing import Any, Generic, ParamSpec

Parameters = ParamSpec("Parameters")


class IMeasurementCalculate(Generic[Parameters], metaclass=ABCMeta):
    @abstractmethod
    def calculate(
        self, *args: Parameters.args, **kwargs: Parameters.kwargs
    ) -> Any:
        """Calculate using the concrete measurement's input signature."""

    @abstractmethod
    def update(self, value: float) -> None:
        """
        Update the measurement value based on new information.

        Args:
            value float: The new information used to update the measurement.
            This could be a new measurement or data\
                        point that affects the measurement's current value.

        Note:
            This method is intended for internal use and should not be publicly
            accessible.
        """
