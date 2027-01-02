from swarmauri_evaluator_trajectory_convergence import (
    TrajectoryConvergenceEvaluator,
)

provider = TrajectoryConvergenceEvaluator()
print(provider.trajectory([[3, 0], [1, 0], [0, 0]], [0, 0]).velocities)
