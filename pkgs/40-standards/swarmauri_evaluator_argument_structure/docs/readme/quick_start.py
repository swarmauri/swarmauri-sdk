from swarmauri_evaluator_argument_structure import ArgumentStructureEvaluator

provider = ArgumentStructureEvaluator()
print(
    provider.evaluate(
        "Ava gave keys to Kai.",
        actor="Ava",
        recipient="Kai",
        action="give",
        theme="keys",
    ).passed
)
