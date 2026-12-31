from swarmauri_evaluator_convergence_stability import (
    ConvergenceStabilityEvaluator,
)

provider = ConvergenceStabilityEvaluator()
print(
    provider.evaluate(
        [0.02, 0.02, 0.02], target=0.05, tolerance=0.01, interval=(0, 0)
    )
)
