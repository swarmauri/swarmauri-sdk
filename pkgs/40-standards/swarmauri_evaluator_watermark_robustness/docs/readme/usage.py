from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator,
)

policy = WatermarkRobustnessEvaluator(thresholds={"original": 0.5})
result = policy.evaluate({"original": 0.0})
assert result.status == "fail"
print(result.status)
