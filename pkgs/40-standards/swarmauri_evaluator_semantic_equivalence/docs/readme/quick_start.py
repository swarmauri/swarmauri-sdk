from swarmauri_evaluator_semantic_equivalence import (
    SemanticEquivalenceEvaluator,
)

provider = SemanticEquivalenceEvaluator()
print(provider.evaluate({"a": "preserved"}, required=["a"]))
