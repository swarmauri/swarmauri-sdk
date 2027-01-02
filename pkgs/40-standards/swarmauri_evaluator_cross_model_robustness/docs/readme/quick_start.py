from swarmauri_evaluator_cross_model_robustness import (
    CrossModelRobustnessEvaluator,
)

provider = CrossModelRobustnessEvaluator()
print(
    provider.evaluate(
        {"a": 0.7, "b": 0.9}, baseline={"a": 0.8, "b": 0.7}
    ).minimum
)
