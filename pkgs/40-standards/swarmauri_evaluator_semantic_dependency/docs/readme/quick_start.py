from swarmauri_evaluator_semantic_dependency import SemanticDependencyEvaluator

provider = SemanticDependencyEvaluator()
print(
    provider.evaluate(
        {"actor": True, "time": True}, requires={"time": ["actor"]}
    ).passed
)
