from swarmauri_evaluator_noninferiority import NoninferiorityEvaluator

provider = NoninferiorityEvaluator()
print(provider.evaluate({"a": (True, True)}, margin=0.05).status)
