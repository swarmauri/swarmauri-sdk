from swarmauri_evaluator_edit_utility import EditUtilityEvaluator

provider = EditUtilityEvaluator()
print(
    provider.evaluate(
        (8, 8), equivalent=True, adherent=True, density=(0.25, 0.25)
    )
)
