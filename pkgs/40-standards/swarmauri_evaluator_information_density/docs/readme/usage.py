from swarmauri_evaluator_information_density import InformationDensityEvaluator

provider = InformationDensityEvaluator()
print(
    provider.evaluate(
        (
            2,
            8,
        ),
        minimum=1,
    )[1]
)
