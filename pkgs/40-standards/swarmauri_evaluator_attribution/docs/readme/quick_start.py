from swarmauri_evaluator_attribution import AttributionEvaluator

provider = AttributionEvaluator()
print(provider.evaluate('May said "ready"', speaker="May", quote="ready"))
