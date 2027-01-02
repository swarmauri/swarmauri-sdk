from swarmauri_evaluator_watermark_performance import (
    WatermarkPerformanceEvaluator,
)

policy = WatermarkPerformanceEvaluator(thresholds={"embedding_ms": 0.5})
result = policy.evaluate({"embedding_ms": 1.0})
assert result.status == "fail"
print(result.status)
