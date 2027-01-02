from swarmauri_evaluator_watermark_visibility import (
    WatermarkVisibilityEvaluator,
)

policy = WatermarkVisibilityEvaluator(thresholds={"coverage": 0.5})
result = policy.evaluate({"coverage": 0.5})
assert result.status == "pass"
print(result.status)
