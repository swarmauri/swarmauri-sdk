from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_measurement_coverage import CoverageMeasurement
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(MeasurementBase, "ConstraintCoverageMeasurement")
class ConstraintCoverageMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure effective rule exposure across matched prompt comparisons."""

    type: Literal["ConstraintCoverageMeasurement"] = (
        "ConstraintCoverageMeasurement"
    )

    unit: str = "fraction"

    def calculate(self, data, *, minimum=1):
        """Fraction of constraints changing at least minimum prompts."""
        if (
            not isinstance(data, dict)
            or not data
            or type(minimum) is not int
            or minimum < 1
        ):
            raise ValueError(
                "Expected named comparisons and positive threshold"
            )
        flags = []
        for key, rows in data.items():
            if not isinstance(key, str) or not key.strip():
                raise ValueError("Expected rule ID")
            changes = 0
            for pair in rows:
                if (
                    not isinstance(pair, (list, tuple))
                    or len(pair) != 2
                    or not all(isinstance(x, str) for x in pair)
                ):
                    raise ValueError("Expected prompt pairs")
                changes += pair[0] != pair[1]
            flags.append((changes >= minimum,))
        result = CoverageMeasurement().evaluate(flags)
        self.update(result)
        return result

    def evaluate(self, data, *, minimum=1):
        return self.calculate(data, minimum=minimum)
