from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.observations import numbers

from random import Random
from dataclasses import dataclass
from statistics import mean
from swarmauri_measurement_percentile import PercentileMeasurement
from swarmauri_measurement_theil_sen_slope import TheilSenSlopeMeasurement


@dataclass(frozen=True)
class BlockInterval:
    estimate: float
    low: float
    high: float
    confidence: float


@ComponentBase.register_type(MeasurementBase, "BlockBootstrapMeasurement")
class BlockBootstrapMeasurement(MeasurementBase, MeasurementCalculateMixin):
    """Estimate a statistic interval with circular block resampling."""

    type: Literal["BlockBootstrapMeasurement"] = "BlockBootstrapMeasurement"

    unit: str = "statistic"

    def calculate(
        self,
        values,
        *,
        block,
        statistic=mean,
        resamples=2000,
        confidence=0.95,
        seed=824,
        residual_slope=False,
    ):
        xs = numbers(values)
        n = len(xs)
        if (
            type(block) is not int
            or not 1 <= block < n
            or type(resamples) is not int
            or resamples < 2
            or type(seed) is not int
            or not 0 < numbers([confidence])[0] < 1
        ):
            raise ValueError("Invalid resampling parameters")
        rng = Random(seed)
        if residual_slope:
            if statistic is not mean:
                raise ValueError("Slope mode defines its statistic")
            slope = TheilSenSlopeMeasurement()

            def statistic(row):
                return slope.evaluate(range(n), row)

        point = numbers([statistic(tuple(xs))])[0]
        line = [point * i if residual_slope else 0 for i in range(n)]
        errors = [x - y for x, y in zip(xs, line)]
        stats = []
        for _ in range(resamples):
            row = []
            while len(row) < n:
                start = rng.randrange(n)
                row.extend(errors[(start + i) % n] for i in range(block))
            stats.append(statistic(tuple(y + e for y, e in zip(line, row))))

        def q(p):
            return float(PercentileMeasurement(percentile=p).calculate(stats))

        tail = 50 * (1 - confidence)
        self.update(point)
        return BlockInterval(point, q(tail), q(100 - tail), confidence)

    evaluate = calculate
