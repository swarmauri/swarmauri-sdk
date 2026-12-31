from swarmauri_evaluator_watermark_robustness import (
    WatermarkRobustnessEvaluator,
)

policy = WatermarkRobustnessEvaluator(thresholds={"original": 0.5})
result = policy.evaluate({"original": 0.5})
assert result.status == "pass"
print(result.status)
