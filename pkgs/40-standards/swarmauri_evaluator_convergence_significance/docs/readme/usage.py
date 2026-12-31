from swarmauri_evaluator_convergence_significance import (
    ConvergenceSignificanceEvaluator,
)

provider = ConvergenceSignificanceEvaluator()
print(provider.evaluate([6, 5, 4, 3, 2, 1]))
