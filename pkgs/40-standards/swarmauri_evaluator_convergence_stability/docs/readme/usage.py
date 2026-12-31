from swarmauri_evaluator_convergence_stability import (
    ConvergenceStabilityEvaluator,
)

provider = ConvergenceStabilityEvaluator()
print(
    provider.evaluate(
        [0.3, 0.2, 0.1], target=0.05, tolerance=0.01, interval=(-0.15, -0.05)
    )
)
