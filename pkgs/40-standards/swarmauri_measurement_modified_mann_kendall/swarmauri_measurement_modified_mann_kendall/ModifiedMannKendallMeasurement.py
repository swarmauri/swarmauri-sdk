from swarmauri_base.measurements.MeasurementCalculateMixin import (
    MeasurementCalculateMixin,
)
from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.measurements.MeasurementBase import MeasurementBase
from swarmauri_base.measurements.observations import numbers

from swarmauri_measurement_mann_kendall import MannKendallMeasurement
from itertools import permutations
from random import Random
from dataclasses import dataclass


@dataclass(frozen=True)
class BlockTrend:
    statistic: int
    p_value: float
    blocks: int
    method: str


@ComponentBase.register_type(MeasurementBase, "ModifiedMannKendallMeasurement")
class ModifiedMannKendallMeasurement(
    MeasurementBase, MeasurementCalculateMixin
):
    """Calibrate a Mann-Kendall statistic by permuting consecutive blocks."""

    type: Literal["ModifiedMannKendallMeasurement"] = (
        "ModifiedMannKendallMeasurement"
    )

    unit: str = "p-value"

    def calculate(self, values, *, block, resamples=1999, seed=824):
        xs = numbers(values)
        if (
            type(block) is not int
            or block < 1
            or len(xs) % block
            or len(xs) < 2 * block
            or type(resamples) is not int
            or resamples < 1
            or type(seed) is not int
        ):
            raise ValueError(
                "Need at least two complete blocks and valid sampling options"
            )
        groups = [xs[i : i + block] for i in range(0, len(xs), block)]
        k = len(groups)
        observed = MannKendallMeasurement().calculate(xs)
        # Within-block pairs never change under the null. Center them out.
        cross = [
            [sum((b > a) - (b < a) for a in g for b in h) for h in groups]
            for g in groups
        ]

        def total(order):
            return sum(
                cross[i][j]
                for pos, i in enumerate(order)
                for j in order[pos + 1 :]
            )

        cutoff = abs(total(range(k)))
        exact = k <= 8
        rng = Random(seed)
        orders = (
            permutations(range(k))
            if exact
            else (rng.sample(range(k), k) for _ in range(resamples))
        )
        hits = count = int(not exact)
        for order in orders:
            count += 1
            hits += abs(total(order)) >= cutoff
        p = hits / count
        self.update(p)
        return BlockTrend(observed, p, k, "exact" if exact else "monte_carlo")

    evaluate = calculate
