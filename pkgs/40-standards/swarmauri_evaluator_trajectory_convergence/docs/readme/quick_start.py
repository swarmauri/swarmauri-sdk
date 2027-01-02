from swarmauri_evaluator_trajectory_convergence import (
    TrajectoryConvergenceEvaluator,
)

provider = TrajectoryConvergenceEvaluator()
print(provider.evaluate([8, 4, 1]).direction)
