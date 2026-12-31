from swarmauri_evaluator_watermark_provenance import (
    WatermarkProvenanceEvaluator,
)

policy = WatermarkProvenanceEvaluator(
    thresholds={"signature_verification": 0.5}
)
result = policy.evaluate({"signature_verification": 0.5})
assert result.status == "pass"
print(result.status)
