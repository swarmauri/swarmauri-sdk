from swarmauri_evaluator_preservation import PreservationEvaluator

print(
    PreservationEvaluator().evaluate([{"x": True}, {"x": False}])["accepted"]
)
