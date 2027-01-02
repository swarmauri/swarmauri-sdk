from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)


from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from dataclasses import dataclass
from random import Random
from statistics import mean
from swarmauri_base.measurements.observations import numbers
from swarmauri_measurement_percentile import PercentileMeasurement


@dataclass(frozen=True)
class Interval:
    estimate: float
    low: float
    high: float
    n: int
    resamples: int
    confidence: float
    seed: int


def change(rows):
    return mean(b - a for a, b in rows)


@ComponentBase.register_type(MeasurementBase, "PairedBootstrapMeasurement")
class PairedBootstrapMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Estimate uncertainty by resampling complete task pairs."""

    type: Literal["PairedBootstrapMeasurement"] = "PairedBootstrapMeasurement"

    unit: str = "statistic"

    def calculate(
        self,
        observations,
        *,
        statistic=change,
        resamples=2000,
        confidence=0.95,
        seed=814,
    ):
        if (
            not observations
            or type(resamples) is not int
            or resamples < 2
            or type(seed) is not int
            or type(confidence) not in (int, float)
            or not 0 < confidence < 1
        ):
            raise ValueError(
                "Expected observations and valid sampling options"
            )
        rows = tuple(observations.values())
        if statistic is change:
            for a, b in rows:
                numbers([a, b])
        rng = Random(seed)
        n = len(rows)
        point = numbers([statistic(rows)])[0]
        values = numbers(
            statistic(rng.choices(rows, k=n)) for _ in range(resamples)
        )
        tail = 50 * (1 - confidence)

        def quantile(p):
            return float(PercentileMeasurement(percentile=p).calculate(values))

        result = Interval(
            point,
            quantile(tail),
            quantile(100 - tail),
            n,
            resamples,
            confidence,
            seed,
        )
        self.update(result)
        return result

    def evaluate(self, subject, **kwargs):
        return self.calculate(subject, **kwargs)
