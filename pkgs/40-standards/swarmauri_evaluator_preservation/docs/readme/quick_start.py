from swarmauri_evaluator_preservation import PreservationEvaluator

print(
    PreservationEvaluator().evaluate([{"x": False}, {"x": True}])["accepted"]
)
