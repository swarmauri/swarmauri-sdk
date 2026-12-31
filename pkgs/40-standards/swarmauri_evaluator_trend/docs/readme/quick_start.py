from swarmauri_evaluator_trend import TrendEvaluator

provider = TrendEvaluator()
print(provider.evaluate([-3, -2, -1]).direction)
