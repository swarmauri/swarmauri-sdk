from swarmauri_evaluator_pareto import ParetoEvaluator

provider = ParetoEvaluator()
print(provider.evaluate({"a": [1], "b": [2]}, directions=["min"]).members)
