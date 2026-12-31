from swarmauri_evaluator_semantic_retention import SemanticRetentionEvaluator

provider = SemanticRetentionEvaluator()
print(provider.evaluate(([1, 0.5],), minimum=1)[1])
