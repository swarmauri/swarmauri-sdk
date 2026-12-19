from typing import Literal

import pandas as pd
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from swarmauri_core.measurements.types import Distribution
from swarmauri_base.measurements.contracts import RatioMeasurementBase


@ComponentBase.register_type(MeasurementBase, "RatioOfSumsMeasurement")
class RatioOfSumsMeasurement(RatioMeasurementBase, MeasurementCalculateMixin):
    """
    A measurement class to calculate the ratio of the sum of two columns in a
    DataFrame.
    """

    unit: str = "percentage"
    type: Literal["RatioOfSumsMeasurement"] = "RatioOfSumsMeasurement"

    def calculate(
        self, data: pd.DataFrame, column_a: str, column_b: str
    ) -> float:
        """
        Calculate the ratio of the sum of two columns in a DataFrame.

        Parameters:
            data (pd.DataFrame): The input DataFrame.
            column_a (str): The name of the first column.
            column_b (str): The name of the second column.

        Returns:
            float: The ratio of the sum of the two columns.
        """
        sum_a = data[column_a].sum()
        sum_b = data[column_b].sum()

        if sum_b == 0:
            raise ValueError(
                f"The sum of column '{column_b}' is zero, cannot divide by "
                f"zero."
            )

        return sum_a / sum_b

    def evaluate(
        self, numerator: Distribution, denominator: Distribution
    ) -> float:
        import pandas as pd

        return self.calculate(
            pd.DataFrame(
                {"a": pd.Series(numerator), "b": pd.Series(denominator)}
            ),
            "a",
            "b",
        )
