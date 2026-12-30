from swarmauri_evaluator_watermark_detection import WatermarkDetectionEvaluator

policy = WatermarkDetectionEvaluator(thresholds={"precision": 0.5})
result = policy.evaluate({"precision": 0.5})
assert result.status == "pass"
print(result.status)
