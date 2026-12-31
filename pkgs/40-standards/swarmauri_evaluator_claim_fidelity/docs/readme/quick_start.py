from swarmauri_evaluator_claim_fidelity import ClaimFidelityEvaluator

provider = ClaimFidelityEvaluator()
print(provider.evaluate({"a": "preserved", "b": "omitted"}).retention)
