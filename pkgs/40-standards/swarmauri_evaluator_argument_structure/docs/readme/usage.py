from swarmauri_evaluator_argument_structure import ArgumentStructureEvaluator

provider = ArgumentStructureEvaluator()
print(
    provider.evaluate(
        "Kai gave keys to Ava.",
        actor="Ava",
        recipient="Kai",
        action="give",
        theme="keys",
    ).passed
)
