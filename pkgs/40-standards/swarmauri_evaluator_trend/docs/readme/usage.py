from swarmauri_evaluator_trend import TrendEvaluator

provider = TrendEvaluator()
print(provider.evaluate([9, 6, 3], times=[0, 2, 4]).slope)
