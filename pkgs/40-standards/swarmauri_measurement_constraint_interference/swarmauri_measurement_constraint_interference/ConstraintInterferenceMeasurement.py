from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_measurement_coverage import CoverageMeasurement
from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


@ComponentBase.register_type(
    MeasurementBase, "ConstraintInterferenceMeasurement"
)
class ConstraintInterferenceMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Measure matched losses between constraint policies."""

    type: Literal["ConstraintInterferenceMeasurement"] = (
        "ConstraintInterferenceMeasurement"
    )

    unit: str = "fraction"

    def calculate(self, before, after, *, protect, improve=None):
        """Task loss rate, optionally paired with a simultaneous gain."""
        if (
            not isinstance(before, dict)
            or not isinstance(after, dict)
            or not before
            or before.keys() != after.keys()
        ):
            raise ValueError("Expected matched task IDs")
        if improve == protect or not isinstance(protect, str) or not protect:
            raise ValueError("Use distinct constraint IDs")
        events = []
        for k, row in before.items():
            new = after[k]
            for obs in (row, new):
                if not isinstance(obs, dict) or any(
                    type(obs.get(c)) is not bool
                    for c in (protect, improve)
                    if c is not None
                ):
                    raise ValueError("Missing or nonboolean constraint")
            lost = row[protect] and not new[protect]
            gain = improve is None or (not row[improve] and new[improve])
            events.append((lost and gain,))
        rate = CoverageMeasurement().evaluate(events)
        self.update(rate)
        return rate

    evaluate = calculate
