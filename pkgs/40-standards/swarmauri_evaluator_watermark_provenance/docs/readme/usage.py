from swarmauri_evaluator_watermark_provenance import (
    WatermarkProvenanceEvaluator,
)

policy = WatermarkProvenanceEvaluator(
    thresholds={"signature_verification": 0.5}
)
result = policy.evaluate({"signature_verification": 0.0})
assert result.status == "fail"
print(result.status)
