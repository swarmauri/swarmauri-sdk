from typing import Literal
from swarmauri_base.ComponentBase import ComponentBase
from swarmauri_base.evaluators.StructuredEvaluatorBase import (
    StructuredEvaluatorBase,
)
from dataclasses import dataclass
from swarmauri_evaluator_trend import TrendEvaluator, TrendResult
from math import isfinite
from swarmauri_base.measurements.pairwise import lp
from swarmauri_measurement_directional_alignment import (
    DirectionalAlignmentMeasurement,
)
from swarmauri_measurement_relative_convergence import (
    RelativeConvergenceMeasurement,
)
from swarmauri_measurement_convergence_velocity import (
    ConvergenceVelocityMeasurement,
)
from swarmauri_measurement_convergence_acceleration import (
    ConvergenceAccelerationMeasurement,
)


@dataclass(frozen=True)
class Convergence:
    progress: float
    slope: float
    direction: str
    distances: tuple
    relative: tuple
    velocities: tuple
    accelerations: tuple
    alignments: tuple
    trend: TrendResult | None = None


@ComponentBase.register_type(
    StructuredEvaluatorBase, "TrajectoryConvergenceEvaluator"
)
class TrajectoryConvergenceEvaluator(StructuredEvaluatorBase):
    """Assess distance changes across ordered observations."""

    type: Literal["TrajectoryConvergenceEvaluator"] = (
        "TrajectoryConvergenceEvaluator"
    )

    def evaluate(self, subject, *, times=None, tolerance=0.0) -> Convergence:
        ds = tuple(subject)
        ts = tuple(range(len(ds))) if times is None else tuple(times)
        if (
            len(ds) < 2
            or len(ts) != len(ds)
            or any(
                type(x) not in (float, int) or not isfinite(x)
                for x in (*ds, *ts, tolerance)
            )
            or min(ds) < 0
            or tolerance < 0
        ):
            raise ValueError("Need aligned times and finite distances")
        dt = [b - a for a, b in zip(ts, ts[1:])]
        speed = ConvergenceVelocityMeasurement().evaluate
        velocities = tuple(speed(a, b, t) for a, b, t in zip(ds, ds[1:], dt))
        acceleration = ConvergenceAccelerationMeasurement().evaluate
        accelerations = tuple(
            acceleration(a, b, dt[i] / 2 + dt[i + 1] / 2)
            for i, (a, b) in enumerate(zip(velocities, velocities[1:]))
        )
        relative = RelativeConvergenceMeasurement().evaluate
        fit = TrendEvaluator().evaluate(ds, times=ts, tolerance=tolerance)
        direction = {
            "increasing": "away",
            "decreasing": "toward",
            "stable": "stable",
        }[fit.direction]
        return Convergence(
            ds[-2] - ds[-1],
            fit.slope,
            direction,
            ds,
            tuple(relative(ds[0], d) for d in ds),
            velocities,
            accelerations,
            (),
            fit,
        )

    def trajectory(
        self, points, target, *, times=None, tolerance=0.0, distance=None
    ) -> Convergence:
        """Use Euclidean distance by default and cosine for alignment."""
        from dataclasses import replace

        points = tuple(tuple(row) for row in points)
        target = tuple(target)
        alignment = DirectionalAlignmentMeasurement().evaluate
        alignments = tuple(
            alignment(a, b, target) for a, b in zip(points, points[1:])
        )
        if distance is None:

            def distance(x, y):
                return lp(x, y, 2)

        result = self.evaluate(
            [distance(p, target) for p in points],
            times=times,
            tolerance=tolerance,
        )
        return replace(result, alignments=alignments)
